#!/bin/bash
# Bygger hele nettstedet til dist/: forsiden i roten og kurset under /course/.
set -eux

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export FUTURECODER_LANGUAGE=no

bash scripts/build.sh
