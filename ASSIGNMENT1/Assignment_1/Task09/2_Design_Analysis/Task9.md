# Task 9 - Evaluate the Memory Hierarchy and I/O Systems

## Typical hierarchy

| Level | Typical access | Typical size |
|---|---:|---:|
| Register | 0.25-1 ns | KB |
| L1/L2 cache | 1-20 ns | tens of KB to tens of MB |
| Main memory | 50-150 ns | GB |
| SSD | 20-150 microseconds | hundreds of GB to TB |
| HDD | 2-10 ms | TB |
| Network storage | 1 ms to tens of ms | PB scale |

## Data placement

- Brake-sensor samples: registers and safety-partition memory; small bounded journal only.
- Timetable: server memory cache plus replicated disk/database storage.
- Smart-card transactions: kiosk RAM only during processing, secure terminal memory, then authenticated server storage.
- CCTV recordings: camera buffers -> RAM -> local high-speed SSD -> clustered archive/storage.
- Control-room fare records: replicated database on SSD with logs and backups.

DMA transfers camera recordings directly between a ring buffer and disk/controller memory, with CPU intervention only at block completion. It avoids millions of interrupts and CPU polling. Interrupt-driven I/O suits slow or sparse events. Programmed I/O is suitable for tightly controlled small register operations, not 2 GB recording transfers.

## Cache effect

The timetable hot set should remain in cache or in-memory structures. Cached look-ups avoid disk and network latency. A cache miss may be resolved by main memory or a database on SSD.

## Measurement interpretation

The program produced:

- Case A: 110.800 ns
- Case B: 4.978 ns
- Case C: 2.090 ns

In case A, SSD misses dominate because cache and memory hit ratios leave substantial 1% SSD probability. Raising cache hit ratio 1 percentage point is worth more than raising memory hit ratio 0.1 percentage point near the cache working set, but exact benefit can be measured with the formulas.
