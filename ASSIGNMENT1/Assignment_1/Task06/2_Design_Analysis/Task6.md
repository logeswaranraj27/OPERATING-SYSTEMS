# Task 6 - Evaluate Process Control System Calls

| Call | Meaning |
|---|---|
| `fork()` | Creates a child as a copy of the process address space at the logical level; Linux uses copy-on-write |
| `exec()` | Replaces the address space with a new executable |
| `wait()` / `waitpid()` | Parent waits and collects child termination status |
| `exit()` | Child or process terminates and releases most resources |

The shell forks a child, the child calls `exec()` for the command, and the parent calls `waitpid()` for exit status or signal termination. `fflush(stdout)` is called before `fork()` to prevent a copied stdio buffer from printing pending output twice.

## Zombies and orphans

A zombie is a terminated child whose exit status remains in the process table because the parent has not called `wait()`. It holds no normal heap, stack or open file resources; it mainly holds its process-table entry and exit status. The parent removes it by waiting. A reparented orphan is a child whose parent exited; it is adopted by an init/subreaper process, which later waits for it.

## Why fork then exec

The separation lets the shell set redirections, pipes and environment in the child before the executable is replaced. A single combined call would remove this useful intermediate setup and would be a less flexible process-control interface.

## Alternative: `posix_spawn`

`posix_spawn` can start 1,000 commands faster than repeated fork/exec where process creation is expensive. Copy-on-write reduces fork memory copying, but exec replaces the address space. `posix_spawn` can be less flexible for arbitrary shell setup. Threads share an address space and require more careful isolation; processes provide stronger isolation.
