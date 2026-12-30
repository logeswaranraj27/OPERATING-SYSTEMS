# Task 11 - Recommend and Defend the Operating-System Plan

| Environment | OS type | Structure | Key services and I/O |
|---|---|---|---|
| Train-control unit | Certified hard RTOS | Microkernel or partitioned kernel | Static partitions, watchdog, interrupt handling, safety bus, signed update |
| Platform display | Embedded Linux or RTOS | Minimal monolithic/modular | Framebuffer, Ethernet, kiosk-style UI, watchdog |
| Ticket kiosk | Hardened embedded Linux | Modular monolithic plus process isolation | Payment partition, local transaction log, secure network and TPM |
| Staff handheld | Mobile OS | Android/Linux hybrid | Battery scheduling, app sandbox, VPN, encryption |
| Control room | Linux cluster | Modular monolithic with VMs/containers | Journaling, replicated database, fail-over, monitoring |
| CCTV analytics | Linux SMP/NUMA cluster | Modular monolithic, distributed services | DMA, zero-copy networking, GPU/CPU pipelines, distributed storage |
| Inter-line link | Hardened distributed gateway | Modular or microkernel-style services | Mutual authentication, firewalls, QoS, duplicate prevention |

## Why this plan

The five-millisecond brake deadline must never share scheduling or update dependencies with non-safety software. It therefore requires a certified real-time safety partition. The control room and CCTV systems need throughput and scalable updates, so Linux clusters are appropriate. Handhelds need battery efficiency and application ecosystems, so Android is more suitable than a desktop OS.

## Limitations and risks

- Certification and long-term RTOS qualification are costly.
- Cluster state requires split-brain protection and tested fail-over.
- DMA and camera pipelines require bandwidth and memory planning.
- Signed software updates are essential but can still be faulty.
- Inter-line gateways expand the security boundary.

## Five-line city network

The plan scales by adding nodes, camera pipelines and gateway capacity. Shared passenger records need a distributed database with regional replicas and strong identity/privacy controls. Safety control should remain local and fail-safe even if the wide-area network stops.
