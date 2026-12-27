#!/usr/bin/env python3
"""Canny image node from the team guide. See ../README.txt for startup."""
from time import monotonic

import cv2
import rclpy
from cv_bridge import CvBridge, CvBridgeError
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image


class CameraNode(Node):
    def __init__(self):
        super().__init__("camera_node")
        self.bridge = CvBridge()
        self.pub = self.create_publisher(Image, "/camera/edges", 2)
        self.sub = self.create_subscription(
            Image, "/camera/image_raw", self.process, qos_profile_sensor_data
        )
        self.start = None
        self.count = 0
        self.get_logger().info("원본 영상 대기 중 /camera/image_raw")

    def process(self, msg):
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray, 80, 160)
            out = self.bridge.cv2_to_imgmsg(edges, encoding="mono8")
            out.header = msg.header
            self.pub.publish(out)
        except (CvBridgeError, cv2.error) as exc:
            self.get_logger().error(str(exc), throttle_duration_sec=2.0)
            return
        now = monotonic()
        if self.start is None:
            self.start = now
            self.get_logger().info(f"첫 영상 수신 {msg.width}x{msg.height} ({msg.encoding})")
            return
        self.count += 1
        elapsed = now - self.start
        if elapsed >= 2.0:
            self.get_logger().info(f"윤곽선 처리 속도 {self.count / elapsed:.1f} FPS")
            self.start, self.count = now, 0


def main():
    rclpy.init()
    node = CameraNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
