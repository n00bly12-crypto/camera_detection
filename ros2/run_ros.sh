#!/usr/bin/env bash
set -e
cd -- "$(dirname -- "$0")"
source /opt/ros/humble/setup.bash
case "${1:-}" in
    objects) node=object_detection_node.py ;;
    canny)   node=camera_node.py ;;
    *) echo "Usage: bash run_ros.sh objects|canny" >&2; exit 2 ;;
esac
shift
exec /usr/bin/python3 -sB "$node" "$@"
