# Week 2 - Work

## Goals

- To understand and implement scalability in Kubernetes using a real microservices application
- To deploy and analyze the Google Online Boutique application
- To learn the basics of eBPF and its role in system monitoring
- To perform profiling of containerized applications without modifying code
- To explore how system-level observability works in Kubernetes environments

## Work Done

- Successfully deployed the Online Boutique microservices application in Kubernetes
- Performed horizontal scaling of the frontend service using kubectl scale
- Generated load using curl commands and observed traffic distribution across pods
- Implemented CPU profiling using eBPF (profile:hz) to analyze process activity
- Monitored network traffic and file I/O operations using eBPF tracepoints
- Used filters in eBPF to focus on specific services like shippingservice
- Verified system behavior using tools like kubectl top and kubectl logs

## Blockers

- Initial confusion in understanding why some eBPF commands produced no output

## Next Steps

- Explore application-level profiling using py-spy for function-level performance analysis
- Set up and use Pyroscope for continuous profiling of applications
- Compare eBPF and application-level profiling tools for different use cases
