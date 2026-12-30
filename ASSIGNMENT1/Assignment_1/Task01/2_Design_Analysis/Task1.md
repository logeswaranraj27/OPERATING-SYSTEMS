# Task 1 - Evaluate the Requirements of Each Computing Environment

## Ranked requirements

| Environment | 1st requirement | 2nd requirement | 3rd requirement | Justification |
|---|---|---|---|---|
| Train-control unit | Hard real-time safety | Reliability/isolation | Security | A 5 ms emergency brake deadline is safety-critical. The OS must isolate faults and reject unauthorised commands. |
| Platform displays | Availability | Throughput | Security | Delayed or stale passenger information affects operations. Display workloads are periodic but less critical than train control. |
| Ticket kiosk | Security/reliability | Usability | Throughput | Card and ticket data require secure I/O and process isolation. Recovery must be fast after power loss. |
| Staff handheld | Battery life | Security | Mobility/reliability | A 10-hour shift requires efficient scheduling and radios. Authentication and remote management are essential. |
| Control-room server | Availability | Data integrity | Throughput/security | The timetable, positions and fares must remain available; corruption or unauthorised changes are unacceptable. |
| CCTV analytics server | Throughput | Latency | Reliability/security | 600 cameras initially and 2,400 later require many cores and parallel data pipelines. |
| Inter-line data link | Integrity/security | Availability | Low latency | Train and fare information must be authenticated and delivered without loss or duplication. |

## Conflicting requirements

- Hard deadline versus background services: a general-purpose OS can delay safety code through scheduling, antivirus, indexing and updates.
- Fast recovery versus strict availability: live updates may require in-place patching or rolling fail-over.
- Battery life versus always-on radio: handheld power management conflicts with immediate connectivity.
- CCTV throughput versus memory and storage cost: more cameras require more cores and network/disk bandwidth.
- Shared passenger data versus strong privacy: analytics need useful records, but the service must minimise personal data.

## Passenger-safety rank

1. Train braking and fail-safe control
2. Control-room position/timetable integrity
3. Radio and inter-line integrity
4. Platform and kiosk services

## Operating-system history

- Batch and mainframe ideas support unattended control-room processing and accounting.
- Multiprogramming supports the server and CCTV workloads.
- Time-sharing supports staff terminals and maintenance work.
- Personal-computer and mobile systems inform handset and kiosk trade-offs.
- Distributed and networked systems justify fail-over and replicated metro data.

## General-purpose OS on every device

A desktop OS would have no hard deadline guarantee; worst-case emergency-brake response is unbounded under sufficient load or preemption. Memory use would be hundreds of megabytes or more rather than a small embedded kernel. Updates and patches would affect every device, increasing fleet administration. A uniform OS would simplify procurement but be unsafe for the brake unit and inefficient for handhelds.
