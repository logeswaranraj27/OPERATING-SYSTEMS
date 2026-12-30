# CSA04 Operating Systems - Assignment 1

**Student:** LOGESHWARAN R  
**Register Number:** 192511175  
**Title:** Evaluate and Justify the Operating-System Design of a Smart Metro Rail Network

This report contains the evaluated OS plan for Tasks 1-12. Each task folder contains implementation and analysis evidence.

## Executive recommendation

The smart metro should not run one general-purpose desktop OS on every device. It should use:

- a certified hard real-time, partitioned OS on the train;
- hardened embedded Linux or RTOS on displays and kiosks;
- Android on staff handhelds;
- clustered Linux servers for control-room and network services;
- SMP/NUMA or distributed Linux clusters for CCTV analytics;
- hardened distributed gateways for inter-line communication.

The original plan remains suitable for one metro line and should be modified for driverless trains and public-cloud passenger analytics. Safety control remains local and independent from cloud services.

## Task 1 - Requirements

See [Task01](Task01/2_Design_Analysis/Task1.md).

The train brake is the highest-priority safety requirement. A 5 ms deadline is incompatible with unbounded desktop-OS scheduling. Availability and data integrity rank next for the control server. Throughput dominates CCTV analytics, and battery life dominates handhelds.

## Task 2 - OS types

See [Task02](Task02/2_Design_Analysis/Task2.md).

Use an SMP or NUMA CCTV cluster for balanced analytics. Use two or more control-room nodes with state replication and fail-over. A mainframe has stronger vertical scaling and reliability, but it is expensive and can remain a single logical failure domain.

## Task 3 - Structures

See [Task03](Task03/2_Design_Analysis/Task3.md).

The train unit is best served by a microkernel or partitioned kernel. The control room is best served by a modular monolithic Linux kernel with containers or virtual machines.

## Task 4 - Services

See [Task04](Task04/2_Design_Analysis/Task4.md).

The train OS should remove interactive shells, desktop GUI and unrelated services. The control-room server needs protection, accounting, logging, communication and resource management. Ticket-kiosk payment processing must be isolated from UI and network processes.

## Task 5 - System calls

See [Task05](Task05/2_Design_Analysis/Task5.md).

The implementation uses only `open`, `read`, `write`, `close` and `unlink`; the 69-byte event file produced 3 read calls with a 64-byte buffer. Direct-read complexity is O(n/b) for a fixed buffer plus one EOF call.

## Task 6 - Process control

See [Task06](Task06/2_Design_Analysis/Task6.md).

The implementation demonstrates normal exit, exit status 7 and signal 9. The shell may fork and exec for flexibility. `waitpid` prevents zombies and obtains status.

## Task 7 - System programs and design

See [Task07](Task07/2_Design_Analysis/Task7.md).

The boot sequence is firmware, boot loader, kernel, initramfs/root file system and `systemd`. C and controlled assembly are suitable for the safety kernel; C, C++ and Rust are viable for control-room components.

## Task 8 - CPU protection

See [Task08](Task08/2_Design_Analysis/Task8.md).

Privileged instructions must be inaccessible to applications. Interrupt and timer control must remain kernel-managed, and process memory must be protected by page tables or base/limit hardware.

## Task 9 - Memory and I/O

See [Task09](Task09/2_Design_Analysis/Task9.md).

The hierarchy program produced 110.800 ns for case A, 4.978 ns for case B and 2.090 ns for case C. Case A is dominated by the SSD because cache and memory misses leave a large effective miss cost. CCTV recording uses DMA rather than interrupt-per-word transfer.

## Task 10 - Measurements

See [Task10](Task10/2_Design_Analysis/Task10.md).

The programs and scripts measure direct read calls, ordinary function calls, `getpid`, process creation and `/usr/bin/time` kernel/user/real time. The completed Linux output should be pasted into the evidence table after the viva run.

## Task 11 - Final plan

See [Task11](Task11/2_Design_Analysis/Task11.md).

The plan differentiates safety, server, mobile and network requirements. It remains suitable for city scale if nodes, replicated state and gateways scale horizontally and safety decisions remain local.

## Task 12 - Driverless and cloud design

See [Task12](Task12/2_Design_Analysis/Task12.md).

**Decision: MODIFY.** The base plan is retained, but train control receives certified partitioning and a hypervisor, radio fallback and local fail-safe stopping. Cloud passenger analytics is isolated from safety control.
