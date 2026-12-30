# Task 7 - Evaluate System Programs, System Design and Implementation

## System-program categories

- File management: copy, move, link, permissions and archival tools
- Status information: `ps`, `top`, `df`, `dmesg`
- File modification: editors and configuration tools
- Programming support: compilers, assemblers and debuggers
- Program loading: loader and dynamic-linker services
- Communications: SSH, sockets and network utilities
- Background services: schedulers, watchdogs and monitoring agents

## Policy and mechanism

- CPU scheduling mechanism: priorities and run queues. Policy decides whether deadlines or fairness determine priority.
- Memory protection mechanism: paging hardware and address translation. Policy decides permissions and sharing rules.

## Implementation language

The train-control OS should use a small, controlled subset of C plus assembly for architecture-critical code. It may use Rust for new safety components where certification and tool qualification permit it. C++ and unrestricted dynamic allocation should be avoided in the safety partition.

The control-room OS can use C for the kernel and C/C++ or Rust for applications and services. Kernel modules and tools should be carefully signed and maintained.

## Boot sequence

Power-on -> firmware/UEFI self-test -> boot loader -> kernel decompression and initialization -> device discovery -> initramfs/root file system -> first process (`systemd`) -> targets/services.

Loadable modules contain kernel code and data. The kernel validates signatures and ABI, allocates memory, resolves symbols and connects the module to kernel subsystems. A bad module can crash or destabilize the kernel.

## Linux evidence

```bash
uname -a
dmesg | tail
systemd-analyze
systemd-analyze blame
lsmod
```
