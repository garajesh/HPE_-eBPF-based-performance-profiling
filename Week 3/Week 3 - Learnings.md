# Week 3 - Learnings

## What Was Learned

- Understood the difference between application-level profiling (py-spy, Pyroscope) and system-level observability (eBPF)
- Learned how to identify CPU bottlenecks using sampling-based profilers
- Built and instrumented a Flask calculator application with observability hooks
- Integrated OpenTelemetry for traces, metrics, and logs
- Explored continuous profiling concepts using Pyroscope
- Understood how different observability signals (traces, metrics, profiles) complement each other

## Tools or Concepts Explored

- py-spy - On-demand profiling (real-time CPU usage, function-level insights)
- Pyroscope - Continuous profiling and visualization of application performance over time
- OpenTelemetry (OTEL) - Tracing, metrics, and logging instrumentation
- Difference between:
    - Local profiling vs containerized profiling
    - On-demand profiling (py-spy) vs continuous profiling (Pyroscope)

## Open Questions

- How to run py-spy correctly on our application without errors?
- How to check OpenTelemetry traces and metrics easily?
- How to understand which function is slow using profiling tools?
- When should we use py-spy vs Pyroscope?
