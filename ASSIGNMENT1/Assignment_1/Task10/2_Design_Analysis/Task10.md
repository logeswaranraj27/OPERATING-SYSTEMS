# Task 10 - Measure and Compare

## Measurements to record

Use these commands in Linux:

```bash
cd 1_Implementation
gcc -std=c11 -Wall -Wextra -pthread task10.c -o task10
/usr/bin/time -f "real=%e user=%U sys=%S" ./task10

gcc -std=c11 -Wall -Wextra ../Task05/1_Implementation/task5.c -o task5
strace -c ./task5
strace -e trace=read,write,openat ./task5
```

## Expected comparison

| Workload | Relative time |
|---|---|
| Ordinary function x 1,000,000 | Usually fastest |
| `getpid()` x 1,000,000 | Slower but often resolved by vDSO in modern Linux |
| 1,000 fork/wait pairs | Much slower due to process-table and scheduler work |

## Analysis of `getpid()` on Linux

Modern glibc implementations of `getpid()` may use the vDSO, so the call can be answered without an actual mode switch. Kernel calls that validate pointers, enter drivers or modify process state cannot generally use vDSO. Other kernel-maintained read-only values, such as time-of-day and clock, can use vDSO; `read`, `write`, `fork` and `waitpid` cannot bypass the kernel when they require kernel resources.

## Evidence table

| Measurement | Observed | Notes |
|---|---|---|
| 64-byte read | 3 read calls | Includes EOF |
| 8-byte read | 10 reads | Includes EOF |
| 4096-byte read | 2 reads | Includes EOF |
| getpid loop vs ordinary function | Run on Linux and record `/usr/bin/time` | vDSO can reduce kernel switches |
| 1000 fork/wait | Run on Linux and record `/usr/bin/time` | Copy-on-write and wait overhead |
