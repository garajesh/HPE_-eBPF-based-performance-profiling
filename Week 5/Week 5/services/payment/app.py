from flask import Flask, jsonify, request
import time, random
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.resources import Resource
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.flask import FlaskInstrumentor

resource = Resource.create({"service.name": "payment-service"})
provider = TracerProvider(resource=resource)
exporter = OTLPSpanExporter(
    endpoint="http://jaeger.monitoring.svc.cluster.local:4318/v1/traces"
)
provider.add_span_processor(BatchSpanProcessor(exporter))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer(__name__)

app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)

PAYMENT_COUNT = Counter('payment_requests_total', 'Total payments', ['status'])
PAYMENT_LATENCY = Histogram('payment_duration_seconds', 'Payment processing latency')
PAYMENT_AMOUNT = Histogram('payment_amount_dollars', 'Payment amounts', buckets=[10,50,100,500,1000,5000])

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "payment"})

@app.route('/payment/process', methods=['POST'])
@PAYMENT_LATENCY.time()
def process_payment():
    with tracer.start_as_current_span("process-payment") as span:
        data = request.get_json() or {}
        time.sleep(random.uniform(0.05, 0.2))
        amount = data.get('amount', 0)
        span.set_attribute("payment.amount", amount)
        if amount <= 0:
            PAYMENT_COUNT.labels(status='failed').inc()
            span.set_attribute("error", True)
            return jsonify({"error": "invalid amount"}), 400
        PAYMENT_AMOUNT.observe(amount)
        if random.random() < 0.05:
            PAYMENT_COUNT.labels(status='failed').inc()
            span.set_attribute("error", True)
            return jsonify({"error": "payment gateway timeout"}), 503
        PAYMENT_COUNT.labels(status='success').inc()
        payment_id = f"pay_{int(time.time())}_{random.randint(1000,9999)}"
        span.set_attribute("payment.id", payment_id)
        return jsonify({"payment_id": payment_id, "amount": amount, "status": "processed"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
