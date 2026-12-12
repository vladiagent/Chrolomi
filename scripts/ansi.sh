#!/usr/bin/env bash
# The first row shows SGR backgrounds 40–47, the second shows 100–107.
for base in 40 100; do
    for ((i=0; i<8; i++)); do
        printf '\033[%sm    \033[0m ' "$((base + i))"
    done
    printf '\n'
done
