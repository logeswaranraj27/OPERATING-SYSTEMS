#!/bin/sh
set -e

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

compile_and_run() {
    source_dir=$1
    source_file=$2
    output_name=$3
    cd "$ROOT/$source_dir"
    gcc -std=c11 -Wall -Wextra "$source_file" -o "$output_name"
    ./"$output_name"
}

compile_and_run "Task05/1_Implementation" "task5.c" "task5"
compile_and_run "Task06/1_Implementation" "task6.c" "task6"
compile_and_run "Task09/1_Implementation" "task9.c" "task9"

cd "$ROOT/Task10/1_Implementation"
gcc -std=c11 -Wall -Wextra -pthread task10.c -o task10
/usr/bin/time -f "real=%e user=%U sys=%S" ./task10
