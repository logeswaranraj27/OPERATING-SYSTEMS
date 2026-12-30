# Task 8 - Evaluate CPU States and Protection

## CPU modes

The mode bit distinguishes privileged kernel mode from restricted user mode. Privileged instructions include interrupt control, processor halt, I/O port control and protection-register changes. An application normally uses a trap or system call to request those operations.

Interrupts arise from devices, traps arise synchronously from instructions or faults, and the timer interrupt gives the scheduler an opportunity to regain control and avoid starvation.

## Train-control risk

If any program could disable interrupts or halt the processor, it could suppress hazard detection or stop brake execution. The train unit must run safety code with kernel privileges isolated by partitioning and hardware protection. Only certified kernel code should control interrupts and halt.

## Memory protection

Base and limit registers prevent an address outside a process range. Paging adds per-process page tables and permission bits. The brake, fare and infotainment processes should have separate address spaces and, on a hypervisor, separate partitions.

## Alternative: polling

Polling every 5 ms gives a worst-case 5 ms sensor delay plus loop overhead. An interrupt latency around 20 microseconds is much lower. Polling wastes CPU and power continuously. For a safety sensor, an interrupt or dedicated hardware watchdog is preferable, with fixed deadlines and independent timeout monitoring.
