# Task 3 - Evaluate Operating-System Structures

| Structure | Reliability | Performance | Updating |
|---|---|---|---|
| Simple monolithic | Low fault isolation | Fast direct calls | Kernel rebuild or reboot |
| Layered | Better isolation by design | Call overhead between layers | Easier only where interfaces are stable |
| Microkernel | Strong isolation | Message-passing overhead | User services can restart independently |
| Modular monolithic | Moderate; faults vary by module | Fast after loading | Modules can load or unload without full rebuild |
| Hybrid | Balanced | Fast core plus isolated services | Mixed, often modular |

## Train-control unit

Use a certified microkernel or partitioned real-time kernel. Critical braking code must be in an isolated safety partition. Device servers and optional services remain outside the safety partition. Message passing has cost, but deterministic scheduling and fault isolation are more important.

If a monolithic kernel is used, a faulty driver can corrupt kernel memory or deny CPU to braking code. Kernel memory is larger because all services are included, while a microkernel keeps only scheduling, IPC and memory protection in the privileged core.

## Control-room server

Use a modular monolithic kernel such as Linux for compatibility and performance, but isolate applications in containers or virtual machines. Security patches are handled through rolling cluster updates.

## Example structures

- Linux: monolithic modular kernel with loadable modules.
- Windows: hybrid NT kernel with object and executive subsystems.
- Android: Linux kernel plus a mobile service and runtime stack.
- QNX: microkernel with services as processes.
- FreeRTOS: small real-time kernel rather than a full OS.
