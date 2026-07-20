from flask import Flask, render_template_string, request, jsonify
import logging
import ast
import operator

# -------------------- OpenTelemetry Setup --------------------
from opentelemetry import trace, metrics
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import ConsoleMetricExporter, PeriodicExportingMetricReader
from opentelemetry.instrumentation.flask import FlaskInstrumentor

# Tracing setup
trace.set_tracer_provider(TracerProvider())
tracer = trace.get_tracer(__name__)

span_processor = BatchSpanProcessor(ConsoleSpanExporter())
trace.get_tracer_provider().add_span_processor(span_processor)

# Metrics setup
reader = PeriodicExportingMetricReader(ConsoleMetricExporter())
metrics.set_meter_provider(MeterProvider(metric_readers=[reader]))
meter = metrics.get_meter(__name__)

request_counter = meter.create_counter("calculator_requests")

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -------------------- Flask App --------------------
app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)

# -------------------- Safe Eval --------------------
operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

def safe_eval(expr):
    def eval_node(node):
        if isinstance(node, ast.BinOp):
            return operators[type(node.op)](
                eval_node(node.left),
                eval_node(node.right)
            )
        elif isinstance(node, ast.Constant):  
            return node.value
        else:
            raise ValueError("Invalid expression")

    parsed = ast.parse(expr, mode='eval')
    return eval_node(parsed.body)

# -------------------- UI --------------------
HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Calculator</title>
<style>
body {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
    background: #1e1e1e;
    font-family: Arial;
}

.calculator {
    background: #2c2c2c;
    padding: 20px;
    border-radius: 10px;
    width: 260px;
}

.display {
    width: 100%;
    height: 50px;
    background: black;
    color: white;
    text-align: right;
    padding: 10px;
    font-size: 24px;
    border-radius: 5px;
    margin-bottom: 10px;
    overflow-x: auto;
}

.buttons {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
}

button {
    height: 50px;
    font-size: 18px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
}

.operator { background: orange; color: white; }
.equal { background: green; color: white; }
.clear { background: red; color: white; }
.number { background: #444; color: white; }
</style>
</head>

<body>

<div class="calculator">
    <div id="display" class="display">0</div>

    <div class="buttons">
        <button class="clear" onclick="clearDisplay()">C</button>
        <button onclick="append('/')">÷</button>
        <button onclick="append('*')">×</button>
        <button onclick="append('-')">−</button>

        <button class="number" onclick="append('7')">7</button>
        <button class="number" onclick="append('8')">8</button>
        <button class="number" onclick="append('9')">9</button>
        <button class="operator" onclick="append('+')">+</button>

        <button class="number" onclick="append('4')">4</button>
        <button class="number" onclick="append('5')">5</button>
        <button class="number" onclick="append('6')">6</button>
        <button class="equal" onclick="calculate()">=</button>

        <button class="number" onclick="append('1')">1</button>
        <button class="number" onclick="append('2')">2</button>
        <button class="number" onclick="append('3')">3</button>
        <button class="number" onclick="append('0')">0</button>
    </div>
</div>

<script>
let display = document.getElementById("display");

function append(value) {
    if (display.innerText === "0") {
        display.innerText = value;
    } else {
        display.innerText += value;
    }
}

function clearDisplay() {
    display.innerText = "0";
}

function calculate() {
    fetch(`/calculate?expr=${encodeURIComponent(display.innerText)}`) 
        .then(res => res.json())
        .then(data => {
            if (data.result !== undefined) {
                display.innerText = data.result;
            } else {
                display.innerText = "Error";
            }
        });
}
</script>

</body>
</html>
"""

# -------------------- Routes --------------------

@app.route('/')
def home():
    with tracer.start_as_current_span("home_page"):
        request_counter.add(1)
        logger.info("Calculator UI accessed")
        return render_template_string(HTML)


@app.route('/calculate')
def calculate_route():
    with tracer.start_as_current_span("calculate_request"):
        request_counter.add(1)

        expr = request.args.get("expr", "0")

        try:
            result = safe_eval(expr)
            logger.info(f"Calculated: {expr} = {result}")
            return jsonify({"result": result})
        except Exception as e:
            logger.error(f"Error calculating {expr}: {str(e)}")
            return jsonify({"error": "Invalid expression"})

# -------------------- Run --------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
