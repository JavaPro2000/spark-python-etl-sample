#!/usr/bin/env bash

#set -x

curr_dir=$(pwd)

script_dir="$(dirname -- "${BASH_SOURCE[0]}")"
cd "$script_dir/.." || { echo "Error: Could not change directory to $script_dir/.."; exit 1; }

python etl/main.py "$@"

cd "$curr_dir" || { echo "Error: Could not change directory to $curr_dir/.."; exit 1; }
