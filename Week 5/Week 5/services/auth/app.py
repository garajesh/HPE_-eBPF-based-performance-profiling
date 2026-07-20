from flask import Flask, jsonify, request
import time, random
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.resources import Resource
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.flask import FlaskInstrumentor

resource = Resource.create({"service.name": "auth-service"})
provider = TracerProvider(resource=resource)
exporter = OTLPSpanExporter(
    endpoint="http://jaeger.monitoring.svc.cluster.local:4318/v1/traces"
)
provider.add_span_processor(BatchSpanProcessor(exporter))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer(__name__)

app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)

REQUEST_COUNT = Counter('auth_requests_total', 'Total auth requests', ['method', 'status'])
REQUEST_LATENCY = Histogram('auth_request_duration_seconds', 'Auth request latency')
AUTH_FAILURES = Counter('auth_failures_total', 'Total authentication failures')

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "auth"})

@app.route('/auth/token', methods=['POST'])
@REQUEST_LATENCY.time()
def generate_token():
    with tracer.start_as_current_span("generate-token") as span:
        data = request.get_json() or {}
        time.sleep(random.uniform(0.01, 0.05))
        if not data.get('user_id'):
            AUTH_FAILURES.inc()
            REQUEST_COUNT.labels(method='POST', status='401').inc()
            span.set_attribute("error", True)
            return jsonify({"error": "unauthorized"}), 401
        token = f"tok_{data['user_id']}_{int(time.time())}"
        REQUEST_COUNT.labels(method='POST', status='200').inc()
        span.set_attribute("user_id", data['user_id'])
        return jsonify({"token": token, "user_id": data['user_id']})

@app.route('/auth/validate', methods=['POST'])
def validate_token():
    with tracer.start_as_current_span("validate-token") as span:
        data = request.get_json() or {}
        token = data.get('token', '')
        if not token.startswith('tok_'):
            AUTH_FAILURES.inc()
            span.set_attribute("error", True)
            return jsonify({"valid": False}), 401
        return jsonify({"valid": True})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
