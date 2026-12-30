#!/bin/sh
set -e

cd "$(dirname "$0")/../1_Implementation"
gcc -std=c11 -Wall -Wextra -pthread task10.c -o task10
/usr/bin/time -f "real=%e user=%U sys=%S" ./task10
