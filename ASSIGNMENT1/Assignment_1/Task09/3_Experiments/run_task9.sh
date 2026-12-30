#!/bin/sh
set -e
cd "$(dirname "$0")/../1_Implementation"
gcc -std=c11 -Wall -Wextra task9.c -o task9
./task9
