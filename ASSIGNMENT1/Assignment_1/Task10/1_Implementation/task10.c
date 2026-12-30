#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
#include <time.h>

static inline int ordinary(void) {
    return 42;
}

int main(void)
{
    clock_t start;

    start = clock();
    for (long i = 0; i < 1000000L; ++i) {
        (void)ordinary();
    }
    printf("ordinary function clock ticks: %ld\n", clock() - start);

    start = clock();
    for (long i = 0; i < 1000000L; ++i) {
        (void)getpid();
    }
    printf("getpid() clock ticks: %ld\n", clock() - start);

    start = clock();
    for (int i = 0; i < 1000; ++i) {
        pid_t pid = fork();
        if (pid < 0) return 1;
        if (pid == 0) _exit(0);
        (void)waitpid(pid, NULL, 0);
    }
    printf("1000 fork/wait pairs clock ticks: %ld\n", clock() - start);
    return 0;
}
