from flask import Flask, jsonify, request
import time, random
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

GATEWAY_REQUESTS = Counter('gateway_requests_total', 'Total gateway requests', ['bank', 'status'])
GATEWAY_LATENCY = Histogram('gateway_latency_seconds', 'Gateway latency')

BANKS = ['HDFC', 'SBI', 'ICICI', 'AXIS', 'KOTAK']

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "gateway"})

@app.route('/gateway/transfer', methods=['POST'])
@GATEWAY_LATENCY.time()
def transfer():
    data = request.get_json() or {}
    bank = random.choice(BANKS)
    time.sleep(random.uniform(0.1, 0.4))
    if random.random() < 0.03:
        GATEWAY_REQUESTS.labels(bank=bank, status='timeout').inc()
        return jsonify({"error": "bank timeout"}), 504
    GATEWAY_REQUESTS.labels(bank=bank, status='success').inc()
    return jsonify({
        "transfer_id": f"txn_{int(time.time())}",
        "bank": bank,
        "status": "settled"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)