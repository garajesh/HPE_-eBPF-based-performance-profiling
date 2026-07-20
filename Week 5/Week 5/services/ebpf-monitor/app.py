from flask import Flask, jsonify
from prometheus_client import Gauge, generate_latest, CONTENT_TYPE_LATEST
import psutil, time, threading

app = Flask(__name__)

CPU_USAGE = Gauge('ebpf_cpu_usage_percent', 'CPU usage per process', ['pid', 'name'])
MEM_USAGE = Gauge('ebpf_memory_usage_bytes', 'Memory usage per process', ['pid', 'name'])
NET_SENT = Gauge('ebpf_network_bytes_sent', 'Network bytes sent')
NET_RECV = Gauge('ebpf_network_bytes_recv', 'Network bytes received')
CTX_SWITCHES = Gauge('ebpf_context_switches_total', 'Total context switches')

def collect_metrics():
    while True:
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_info']):
            try:
                CPU_USAGE.labels(pid=proc.pid, name=proc.name()).set(proc.cpu_percent())
                MEM_USAGE.labels(pid=proc.pid, name=proc.name()).set(proc.memory_info().rss)
            except:
                pass
        net = psutil.net_io_counters()
        NET_SENT.set(net.bytes_sent)
        NET_RECV.set(net.bytes_recv)
        CTX_SWITCHES.set(psutil.cpu_stats().ctx_switches)
        time.sleep(5)

threading.Thread(target=collect_metrics, daemon=True).start()

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "ebpf-monitor"})

@app.route('/profile')
def profile():
    procs = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_info']):
        try:
            procs.append({
                "pid": proc.pid,
                "name": proc.name(),
                "cpu_percent": proc.cpu_percent(),
                "memory_mb": round(proc.memory_info().rss / 1024 / 1024, 2),
            })
        except:
            pass
    return jsonify(sorted(procs, key=lambda x: x['cpu_percent'], reverse=True)[:10])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=9100)
