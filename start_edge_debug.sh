#!/bin/bash

CHROME_PATH="/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"
DEBUG_PORT=9222
USER_DATA_DIR="/Users/tianyu/Documents/edge_debug_profile"

mkdir -p "$USER_DATA_DIR"

"$CHROME_PATH" \
    --remote-debugging-port=$DEBUG_PORT \
    --user-data-dir="$USER_DATA_DIR"
