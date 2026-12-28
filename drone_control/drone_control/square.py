import math
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from geometry_msgs.msg import PoseStamped

# x = east, y = north, z = up, in meters
CORNERS = [(50.0, 0.0, 10.0), (50.0, 50.0, 10.0), (0.0, 50.0, 10.0), (0.0, 0.0, 10.0)]


class Square(Node):
    def __init__(self):
        super().__init__('square')
        self.pos = None
        self.i = 0                        # which corner we're flying to
        self.create_subscription(PoseStamped, '/mavros/local_position/pose',
                                 self.on_pose, qos_profile_sensor_data)
        self.pub = self.create_publisher(PoseStamped, '/mavros/setpoint_position/local', 10)
        self.create_timer(0.1, self.step)

    def on_pose(self, msg):
        p = msg.pose.position
        self.pos = (p.x, p.y, p.z)

    def step(self):
        if self.pos is None:
            self.get_logger().info('Waiting for position...')
            return
        if self.i >= len(CORNERS):
            return                        # finished, keep hovering
        target = CORNERS[self.i]

        msg = PoseStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.pose.position.x, msg.pose.position.y, msg.pose.position.z = target
        msg.pose.orientation.w = 1.0
        self.pub.publish(msg)

        distance = math.dist(self.pos, target)
        self.get_logger().info(f'Corner {self.i + 1}, {distance:.1f} m away')
        if distance < 0.5:
            self.get_logger().info(f'Reached corner {self.i + 1}')
            self.i += 1


def main(args=None):
    rclpy.init(args=args)
    node = Square()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()