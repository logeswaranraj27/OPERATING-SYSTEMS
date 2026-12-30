# Task 5 - Examine System Calls

## System-call categories

- Process control: `fork`, `exec`, `exit`, `waitpid`.
- File management: `open`, `read`, `write`, `close`, `unlink`.
- Device management: device open/read/ioctl and terminal control.
- Information maintenance: `getpid`, `time`, system/resource queries.
- Communication: sockets, pipes and shared-memory operations.
- Protection: permissions, capabilities and memory-policy controls.

## `read()` step by step

1. The C library wrapper loads the file descriptor and buffer parameters.
2. The wrapper places values in ABI registers or a call block.
3. A trap instruction enters the kernel and sets the mode bit to kernel mode.
4. The kernel validates the descriptor and buffer, performs or schedules I/O and copies data.
5. The kernel returns to user mode and places the byte count or error in the return register.

On Linux, `strace -c` summarises call counts and time. `strace -e trace=read,write,openat` shows individual calls.

## Buffer-size effect

| Buffer | Reads for 69-byte file |
|---:|---:|
| 8 | 10 including EOF |
| 64 | 3 including EOF |
| 4096 | 2 including EOF |

Fewer calls improve overhead but a 4096-byte local buffer is larger. For a large file of n bytes, the direct-read estimate is n/b calls plus EOF.

Executed `strace` evidence:

- 64-byte program: 3 application reads, plus loader read in the `strace -c` process view.
- 8-byte program: 10 application reads including EOF.
- 4096-byte program: 2 application reads including EOF.
- `strace -e trace=read,write,openat` showed the three 64-byte reads: 64 bytes, 5 bytes, and EOF.

## Alternative: `fopen` and `fgets`

The C library normally adds its own 4 KB buffer. One or more `read()` calls fill the library buffer, while `fgets()` may read remaining bytes without a system call. A file of n bytes is therefore approximately n/4096 kernel reads. Library buffering uses additional memory, often one 4 KB buffer plus FILE state and line work.
