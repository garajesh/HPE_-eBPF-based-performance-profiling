# Week 5 - Work

## Goals

- Build a complete microservices-based financial application.
- Integrate observability and profiling components.
- Prepare the platform for performance analysis.
- Distributed tracing and Root Cause analysis.

## Work Done

- Implemented User, Account, Transaction, Fraud, Payment, and Notification microservices.
- Containerized services using Docker and configured service communication.
- Added business workflow logic to simulate financial transactions.
- Integrated OpenTelemetry instrumentation across services.
- Configured and tested Jaeger for distributed tracing.
- Set up Prometheus and Grafana for monitoring and visualization.
- Prepared Kubernetes deployment and service configurations.
- Explored eBPF-based profiling for low-overhead observability.
- Developed traffic generation scripts for workload simulation.
- Performed development and testing entirely in a Linux environment.

## Blockers

- Creating realistic and diverse workload patterns.
- Correlating traces, metrics, and eBPF profiling data.
- Fine-tuning observability components for end-to-end analysis.

## Next Steps

- Improve traffic generation to mimic real-world user behavior.
- Complete observability dashboard and metrics validation.
- Conduct performance testing and bottleneck analysis.
- Implement root cause analysis using collected telemetry data.
