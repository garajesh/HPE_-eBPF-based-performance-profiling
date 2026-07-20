# Week 3 - Work

## Goals

- Learn application profiling
- Explore py-spy, Pyroscope, and OpenTelemetry
- Deploy app using Docker & Minikube

## Work Done

- Built Flask calculator app with UI
- Added OpenTelemetry (traces, metrics, logs)
- Used py-spy to identify CPU-heavy functions
- Ran Pyroscope in Docker and viewed profiling at localhost:8080
- Profiled a Python task app (CPU) and a Go app (CPU & memory) using Pyroscope
- Deployed app in Docker and Minikube

## Blockers

- py-spy permission issues in Kubernetes
- Confusion between local vs Minikube app
- OTEL output only in console

## Next Steps

- Visualise data collected from OTEL using Grafana
