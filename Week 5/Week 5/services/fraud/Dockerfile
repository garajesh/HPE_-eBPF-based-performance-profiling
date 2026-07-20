FROM python:3.11-slim
WORKDIR /app
RUN pip install flask prometheus-client \
    opentelemetry-api==1.20.0 \
    opentelemetry-sdk==1.20.0 \
    opentelemetry-exporter-otlp-proto-http==1.20.0 \
    opentelemetry-instrumentation-flask==0.41b0 \
    opentelemetry-instrumentation-wsgi==0.41b0
COPY app.py .
EXPOSE 5004
CMD ["python", "app.py"]
