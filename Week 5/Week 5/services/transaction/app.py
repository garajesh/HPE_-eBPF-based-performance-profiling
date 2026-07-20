from flask import Flask, jsonify, request
import time, random
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

TXN_COUNT = Counter('transaction_total', 'Total transactions', ['type', 'status'])
TXN_LATENCY = Histogram('transaction_duration_seconds', 'Transaction duration')

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "transaction"})

@app.route('/transaction/create', methods=['POST'])
@TXN_LATENCY.time()
def create_transaction():
    data = request.get_json() or {}
    txn_type = data.get('type', 'transfer')
    time.sleep(random.uniform(0.02, 0.1))
    if random.random() < 0.02:
        TXN_COUNT.labels(type=txn_type, status='failed').inc()
        return jsonify({"error": "transaction failed"}), 500
    TXN_COUNT.labels(type=txn_type, status='success').inc()
    return jsonify({
        "txn_id": f"t_{int(time.time())}_{random.randint(100,999)}",
        "type": txn_type,
        "status": "committed"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)