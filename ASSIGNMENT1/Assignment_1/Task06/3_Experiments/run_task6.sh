#!/bin/sh
set -e

cd "$(dirname "$0")/../1_Implementation"
gcc -std=c11 -Wall -Wextra -pthread task6.c -o task6
./task6
