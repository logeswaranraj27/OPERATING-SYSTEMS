# Task 2 - Judge the Type of Operating System for Each Environment

| Environment | Recommended type | Rejected alternatives and reasons |
|---|---|---|
| Train-control unit | Certified hard real-time, partitioned embedded RTOS | Desktop OS: no deadline guarantee. Hard real-time scheduler and partitioning are required. |
| Platform displays | Embedded/microcontroller OS or lightweight Linux | Full desktop OS wastes memory and update complexity. |
| Ticket kiosks | Embedded Linux or hardened thin-client OS | Desktop OS provides unnecessary services and a larger attack surface. |
| Staff handheld | Mobile OS (Android) | Embedded OS lacks mature app and radio support. A desktop OS is too power-intensive. |
| Control-room server | Linux cluster using active/passive or active/active fail-over | A single desktop OS is not fault-tolerant. |
| CCTV analytics | SMP or NUMA distributed Linux cluster | Asymmetric multiprocessing is weaker for general analytics balancing. SMP or NUMA can share memory; distributed nodes support scale-out. |
| Inter-line link | Hardened distributed gateway OS | General-purpose desktop OS is unsuitable at a network trust boundary. |

## SMP versus asymmetric multiprocessing

The CCTV server should use symmetric multiprocessing (SMP) or NUMA: all CPUs run the same kernel and can process camera pipelines according to load. Asymmetric multiprocessing can reserve one CPU for networking or storage, but it is harder to scale and leaves processors idle.

## Cluster for the control room

Use at least two cluster nodes with a quorum, replicated state, health checks and fail-over within seconds. No single server should hold the only copy of active timetable state.

## Alternative: one mainframe-class server

| Factor | Cluster | Mainframe |
|---|---|---|
| Availability | No single node failure stops service; seconds of fail-over | Hardware can be highly reliable, but the mainframe remains a single logical failure domain |
| Cost | Lower entry cost, but cluster operations and replication are required | Very high purchase and specialist support cost |
| Scaling throughput | Near-linear for independent partitionable work until shared-state or network limits | Strong vertical scale but high cost per increment |
| Memory | Distributed memory; shared state may need replication | Large shared memory, often simpler programming |
