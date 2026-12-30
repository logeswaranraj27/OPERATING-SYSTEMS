# Task 12 - Re-evaluate and Adapt the Design

## A. Impact analysis

The train-control computer becomes a safety-critical cyber-physical system. It needs a certified real-time OS, hardware partitioning, a hypervisor or partitioned kernel, authenticated radio services and a local fail-safe state. Infotainment or analytics must not affect braking.

Cloud passenger records increase the importance of distributed systems, encryption, identity management, privacy, auditability and graceful operation during cloud outages.

## B. Evaluate the original design

The original differentiated-OS plan remains a strong base, but a generic "RTOS for the train" is insufficient for driverless operation. The control-room cluster may support radio dispatch and shared records, but it is not enough for a safety partition or certified brake decision. The original kiosk, handheld and CCTV choices remain suitable with stronger network security and privacy controls.

## C. Adaptation or redesign

**Decision: MODIFY, not replace the whole design.**

1. Use a certified real-time OS with ARINC-like or MILS-style partitioning on each driverless train.
2. Put braking, traction and perception/obstacle control in safety partitions.
3. Use a separate hypervisor partition for radio, diagnostics and infotainment.
4. Use dual independent radio paths and a fail-safe stopping state.
5. Keep control-room clusters for position and timetable data.
6. Move public mobile-app data to a public cloud using encrypted APIs, tokenized identity and partner-line isolation.
7. Keep personal data in the shared passenger system only when necessary, with regional replicas and deletion/audit controls.

## D. Evidence-based defence

The 5 ms requirement and hazard-braking safety justify a partitioned hard real-time platform. Cloud services are not allowed to control braking and are therefore outside the safety loop. Modifying the plan retains proven clustered server and handheld choices while adding isolation and radio fail-safe requirements.

| Trade-off | Advantage | Risk/limit |
|---|---|---|
| Partitioned RTOS | Deadline and fault isolation | Certification cost |
| Hypervisor | Independent safety/non-safety updates | Hypervisor and separation kernel must be verified |
| Public cloud | Elastic analytics and partner sharing | Network outage, privacy and supplier dependency |
| Local safety state | Safe operation during network loss | Requires correct sensor fusion and bounded local timetable |

## Final decision

Modify the OS plan: retain the differentiated environments, add certification and partitioning to driverless trains, maintain redundant control-room clusters and use a distributed cloud passenger system that never shares the hard real-time control path.
