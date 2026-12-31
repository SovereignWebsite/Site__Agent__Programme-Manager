#!/bin/bash
# show added lines in non-test files of a patch
awk '/^\+\+\+ /{f=$2; next} /^\+/ && f !~ /tests\// && f !~ /README/ {print f": "substr($0,2,220)}' "$1" | awk 'length>40' | head -${2:-8}
