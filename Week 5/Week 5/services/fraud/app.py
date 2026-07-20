from flask import Flask, jsonify, request
import time, random
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.resources import Resource
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.flask import FlaskInstrumentor

resource = Resource.create({"service.name": "fraud-service"})
provider = TracerProvider(resource=resource)
exporter = OTLPSpanExporter(
    endpoint="http://jaeger.monitoring.svc.cluster.local:4318/v1/traces"
)
provider.add_span_processor(BatchSpanProcessor(exporter))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer(__name__)

app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)

FRAUD_CHECKS = Counter('fraud_checks_total', 'Total fraud checks', ['result'])
FRAUD_LATENCY = Histogram('fraud_check_duration_seconds', 'Fraud check latency')
FRAUD_SCORE = Gauge('fraud_risk_score', 'Current fraud risk score')
BLOCKED_TXN = Counter('fraud_blocked_transactions_total', 'Blocked transactions')

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "fraud"})

@app.route('/fraud/check', methods=['POST'])
@FRAUD_LATENCY.time()
def check_fraud():
    with tracer.start_as_current_span("fraud-check") as span:
        data = request.get_json() or {}
        time.sleep(random.uniform(0.03, 0.15))
        amount = data.get('amount', 0)
        score = 0.0
        if amount > 10000: score += 0.4
        if amount > 50000: score += 0.3
        if data.get('new_device'): score += 0.2
        if data.get('foreign_ip'): score += 0.2
        score += random.uniform(0, 0.1)
        score = min(score, 1.0)
        FRAUD_SCORE.set(score)
        span.set_attribute("fraud.score", round(score, 2))
        span.set_attribute("fraud.amount", amount)
        if score > 0.7:
            BLOCKED_TXN.inc()
            FRAUD_CHECKS.labels(result='blocked').inc()
            span.set_attribute("fraud.blocked", True)
            return jsonify({"allowed": False, "score": round(score, 2), "reason": "high risk"})
        FRAUD_CHECKS.labels(result='allowed').inc()
        return jsonify({"allowed": True, "score": round(score, 2)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5004)
