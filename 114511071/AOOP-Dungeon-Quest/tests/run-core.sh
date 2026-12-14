#!/usr/bin/env bash
set -euo pipefail

project_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
test_dir=$(mktemp -d)
trap 'rm -rf -- "$test_dir"' EXIT
mkdir "$test_dir/build"

cd "$project_dir"
"${CXX:-g++}" -std=c++17 -Wall -Wextra -Isrc \
    tests/test.cpp src/Game*.cpp src/Map*.cpp src/Entity.cpp src/Battle.cpp \
    -o "$test_dir/core-tests"

cd "$test_dir"
./core-tests
