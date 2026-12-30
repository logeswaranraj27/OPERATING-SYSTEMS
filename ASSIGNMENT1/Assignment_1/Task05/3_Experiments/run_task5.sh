#!/bin/sh
set -e

cd "$(dirname "$0")/../1_Implementation"
gcc -std=c11 -Wall -Wextra task5.c -o task5
./task5

if command -v strace >/dev/null 2>&1; then
    strace -c ./task5
    strace -e trace=read,write,openat ./task5
else
    echo "strace is not installed"
fi
