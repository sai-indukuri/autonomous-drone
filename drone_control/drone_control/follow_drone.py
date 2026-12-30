import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from geometry_msgs.msg import Twist

GAIN = 1.0        # how strongly it reacts
MAX_TURN = 0.5    # radians per second, about 30 degrees per second


class FollowDrone(Node):
    def __init__(self):
        super().__init__('follow_drone')
        self.subscription = self.create_subscription(Float32, "person_position", self.on_person, 10)
        self.subscription
        self.pub = self.create_publisher(Twist, "/mavros/setpoint_velocity/cmd_vel_unstamped", 10)

    def on_person(self, msg):
        error = msg.data - 0.5
        self.turn = -GAIN * error
        if self.turn > MAX_TURN:
            self.turn = MAX_TURN
        if self.turn < -MAX_TURN:
            self.turn = -MAX_TURN
        DEAD_ZONE = 0.08
        if abs(error) < DEAD_ZONE:
            error = 0.0

        cmd = Twist()
        cmd.angular.z = self.turn
        self.pub.publish(cmd)
        self.get_logger().info(f'person {msg.data:.2f} -> turn {self.turn:+.2f}')


def main(args=None):
    rclpy.init(args=args)
    node = FollowDrone()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()