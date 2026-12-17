"""Week 11 Lab 2: dynamic TF validation.

Reconstructed from the lecturer's circular TF exercise
and the Group 11 dual-frame extension.
"""

import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


class CircleTF(Node):

    def __init__(self):
        super().__init__("circle_tf_node")
        self.broadcaster = TransformBroadcaster(self)
        self.start = self.get_clock().now()
        self.timer = self.create_timer(0.05, self.tick)

    def tick(self):
        now = self.get_clock().now()
        elapsed = (now - self.start).nanoseconds / 1e9
        a = 0.5 * elapsed

        t1 = TransformStamped()
        t1.header.stamp = now.to_msg()
        t1.header.frame_id = "camera_optical_frame"
        t1.child_frame_id = "fake_object"

        t1.transform.translation.x = 0.2 * math.cos(a)
        t1.transform.translation.y = 0.0
        t1.transform.translation.z = 0.5 + 0.2 * math.sin(a)

        t1.transform.rotation.y = math.sin(a / 2)
        t1.transform.rotation.w = math.cos(a / 2)

        b = a + math.pi

        t2 = TransformStamped()
        t2.header.stamp = now.to_msg()
        t2.header.frame_id = "camera_optical_frame"
        t2.child_frame_id = "fake_object_2"

        t2.transform.translation.x = 0.2 * math.cos(b)
        t2.transform.translation.y = 0.0
        t2.transform.translation.z = 0.5 + 0.2 * math.sin(b)

        t2.transform.rotation.y = math.sin(b / 2)
        t2.transform.rotation.w = math.cos(b / 2)

        self.broadcaster.sendTransform([t1, t2])


def main(args=None):
    rclpy.init(args=args)
    node = CircleTF()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
