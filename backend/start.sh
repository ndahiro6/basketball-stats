#!/bin/bash
# Check if an argument is provided
if [ -z "$1" ]; then
  echo "Usage: $0 {api}"
  exit 1
fi

case $1 in

  api)
    echo "Starting Basketball Stats API server..."
    uv run uvicorn api.app:app --host 0.0.0.0 --port 8000 --reload
    ;;

  *)
    echo "Invalid argument: $1"
      exit 1
esac
