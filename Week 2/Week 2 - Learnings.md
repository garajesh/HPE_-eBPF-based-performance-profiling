# Week 2 - Learnings

## What Was Learned

- Learned how to deploy and run a microservices-based application (Online Boutique) in Kubernetes
- Understood horizontal scaling by increasing replicas of the frontend service
- Observed how load is distributed across multiple pods during scaling
- Gained knowledge of eBPF fundamentals and its interaction with the Linux kernel
- Performed basic profiling (CPU, network, I/O) on containerized applications using eBPF

## Tools or Concepts Explored

- Kubernetes Scaling
   - kubectl scale deployment for increasing replicas
   - Load balancing across pods
- Google Online Boutique Application
   - Multi-service architecture (frontend, cart, payment, shipping, etc.)
   - Real-world microservices deployment
-eBPF (bpftrace)
   - CPU profiling using profile:hz
   - Network tracing using tcp_sendmsg
   - File I/O monitoring using syscall tracepoints
- Linux Monitoring Tools
   - kubectl top pods for resource usage
   - kubectl logs for application logs
   - crictl and container inspection
- Container Observability
   - Monitoring container behavior without modifying application code
   - Filtering specific services (like shippingservice, frontend)
  

## Open Questions
   - How can eBPF be integrated with tools like Prometheus and Grafana for visualization?
   - What are the best practices for profiling and optimizing microservices in production?

- 
