#!/usr/bin/env python3
"""X500 ROS 2 Humble: publish a YOLO preview, like the Canny image node.

In Ubuntu 22.04, with the camera publisher or Gazebo bridge running:
    source /opt/ros/humble/setup.bash
    /usr/bin/python3 -s object_detection_node.py
In another sourced terminal, run ros2 run rqt_image_view rqt_image_view
and select /camera/detections. No webcam or flight controller is opened here.
"""
import os
import sys
from pathlib import Path
from time import monotonic

import cv2
import rclpy
from cv_bridge import CvBridge, CvBridgeError
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import Image

# Load Ubuntu's OpenCV and NumPy for cv_bridge before adding the YOLO packages.
version = f"python{sys.version_info.major}.{sys.version_info.minor}"
env = Path(os.getenv("YOLO_ENV", Path.home() / "yolo_env"))
packages = env / "lib" / version / "site-packages"
if packages.is_dir():
    sys.path.insert(0, str(packages))
os.environ.setdefault("YOLO_OFFLINE", "true")
from ultralytics import YOLO


class ObjectDetectionNode(Node):
    def __init__(self):
        super().__init__("object_detection_node")
        default_model = str(Path(__file__).resolve().parents[1] / "models" / "yolo11n.pt")
        weights = Path(self.declare_parameter("model", default_model).value).expanduser()
        if not weights.is_file():
            raise FileNotFoundError(weights)
        self.conf = self.declare_parameter("confidence", 0.45).value
        self.model = YOLO(str(weights))
        self.bridge = CvBridge()
        self.pub = self.create_publisher(Image, "/camera/detections", 2)
        # Keep only the latest frame if inference is slower than the camera.
        qos = QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.sub = self.create_subscription(Image, "/camera/image_raw", self.process, qos)
        self.get_logger().info(f"{weights.name} ready. Waiting for /camera/image_raw")

    def process(self, msg):
        start = monotonic()
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
            result = self.model.predict(frame, imgsz=416, conf=self.conf, verbose=False)[0]
            output = self.bridge.cv2_to_imgmsg(result.plot(), encoding="bgr8")
        except (CvBridgeError, cv2.error) as exc:
            self.get_logger().error(str(exc), throttle_duration_sec=2.0)
            return
        # Also publish frames with no boxes, preserving the original camera time.
        output.header = msg.header
        self.pub.publish(output)
        self.get_logger().info(
            f"{len(result.boxes)} objects | {(monotonic() - start) * 1000:.0f} ms/frame",
            throttle_duration_sec=2.0,
        )


def main():
    rclpy.init()
    node = None
    try:
        node = ObjectDetectionNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
