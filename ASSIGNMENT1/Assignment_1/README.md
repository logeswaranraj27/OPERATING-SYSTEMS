# CSA04 Operating Systems - Assignment 1

**Student:** LOGESHWARAN R  
**Register Number:** 192511175  
**Assignment:** Evaluate and Justify the Operating-System Design of a Smart Metro Rail Network  

## Repository layout

- `Task01/` to `Task12/`: one folder for every task
- `1_Implementation/`: source code and scripts
- `2_Design_Analysis/`: evaluation tables, alternatives and diagrams
- `3_Experiments/`: output, measurements and evidence
- `Assignment_1_Report.pdf`: final assignment report
- `Assignment_1/README.md`: this navigation guide

## Environment

- Linux distribution: Ubuntu 26.04 LTS
- Compiler: GCC 15.2.0
- Compile command:

```bash
gcc -std=c11 -Wall -Wextra -pthread
```

## Run code

Run all completed C programs:

```bash
cd ASSIGNMENTS/Assignment_1
./run_all.sh
```

Individual examples:

```bash
cd Task05/1_Implementation
gcc -std=c11 -Wall -Wextra task5.c -o task5
./task5

cd ../../Task06/1_Implementation
gcc -std=c11 -Wall -Wextra -pthread task6.c -o task6
./task6

cd ../../Task09/1_Implementation
gcc -std=c11 -Wall -Wextra task9.c -o task9
./task9
```

## Task summary

| Task | Area | Deliverable |
|---|---|---|
| 1 | Requirements | Ranked environment table |
| 2 | OS types | OS choice and rejected alternatives |
| 3 | Structures | Structure comparison |
| 4 | Services | Essential and removable services |
| 5 | System calls | `read()` implementation and strace evidence |
| 6 | Process control | `fork`, `exec`, `waitpid` implementation |
| 7 | System programs and design | Boot sequence and policy/mechanism analysis |
| 8 | CPU states | Protection and interrupt analysis |
| 9 | Memory and I/O | Hierarchy calculation program |
| 10 | Measurements | Timing and process-count measurements |
| 11 | Final plan | Integrated OS recommendation |
| 12 | Design challenge | Driverless train and cloud adaptation |

