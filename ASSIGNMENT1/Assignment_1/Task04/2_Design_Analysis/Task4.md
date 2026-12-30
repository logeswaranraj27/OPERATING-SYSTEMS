# Task 4 - Evaluate the Services an Operating System Must Provide

| Service | Train unit | Display | Kiosk | Handheld | Control server | CCTV | Inter-line link |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| User interface | No | Minimal | Touch UI | Yes | CLI/admin UI | CLI/admin UI | Minimal |
| Program execution | Required | Required | Required | Required | Required | Required | Required |
| I/O operations | Required | Required | Required | Required | Required | Required | Required |
| File system | Minimal logging | Minimal cache | Transaction store | App storage | Full/replicated | Recording store | Routing and audit logs |
| Communication | Safety bus/radio | Network | Network | Mobile network | Cluster/network | Camera network | Secure network |
| Error detection | Safety-critical | Required | Required | Required | Required | Required | Required |
| Resource allocation | Static partitioning | Basic | Basic | Dynamic | Dynamic | Parallel allocation | QoS allocation |
| Accounting | Audit | Optional | Payment audit | Usage | Full | Storage/compute | Security audit |
| Protection/security | Highest | High | Highest | High | Highest | High | Highest |

## Services to remove from the train-control unit

Remove general user login, interactive GUI, printing, desktop file browsing, dynamic package installation, ad hoc shell access and unrelated background daemons. Keep bounded memory, deterministic scheduling, I/O, watchdog, logging and authenticated communication.

## Control-room server essentials

Full process and memory protection, strong authentication, encrypted communication, journaling file systems, monitoring, accounting and controlled updates are essential. Cluster membership and health checks are also required.

## Ticket-kiosk isolation

Use process separation and least privilege. The payment process opens the card terminal and owns card secrets. The screen and network process cannot open that process's memory or card-handling device. Separation should use OS memory protection, drivers in privileged mode and, where possible, a separate payment partition or validated payment module.

## Desktop OS versus reduced embedded OS

A full desktop kiosk OS may add gigabytes of storage, hundreds of megabytes of RAM, an interactive shell and many update packages. It can take much longer to boot after a power cut and require a larger patch cycle. A reduced OS usually needs less memory and storage, fewer packages and faster recovery.
