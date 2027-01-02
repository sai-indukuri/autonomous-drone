import math
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from std_msgs.msg import Float32, Float64
from geometry_msgs.msg import Twist
from drone_control.kalman import Kalman

FOV = 60.0
GAIN = 1.0
MAX_TURN = 0.5
LOST_AFTER = 2.0


def wrap(angle):
    return (angle + 180) % 360 - 180


class FollowKalman(Node):
    def __init__(self):
        super().__init__('follow_kalman')
        self.heading = None
        self.kf = None
        self.create_subscription(Float64, '/mavros/global_position/compass_hdg',
                                 self.on_heading, qos_profile_sensor_data)
        self.create_subscription(Float32, 'person_position', self.on_person, 10)
        self.pub = self.create_publisher(Twist, '/mavros/setpoint_velocity/cmd_vel_unstamped', 10)

    def now(self):
        return self.get_clock().now().nanoseconds / 1e9

    def on_person(self, msg):
        if self.heading is None:
            return
        direction = self.heading + (msg.data - 0.5) * FOV
        if self.kf is None:
            self.kf = Kalman(direction)
            self.time = self.now()
        else:
            self.kf.update(self.kf.x + wrap(direction - self.kf.x))
        self.seen = self.now()

    def on_heading(self, msg):
        self.heading = msg.data
        if self.kf is None:
            return
        cmd = Twist()
        if self.now() - self.seen > LOST_AFTER:
            self.get_logger().warn('Lost them, stopping')
            self.kf = None
            self.pub.publish(cmd)
            return
        curr = self.now()
        dt = curr - self.time
        self.time = curr
        self.kf.predict(dt)
        angle = wrap(self.kf.x - self.heading)
        catch_up = GAIN * angle / FOV
        speed = math.radians(self.kf.v)
        turn = -(catch_up + speed)
        if turn < -MAX_TURN:
            turn = -MAX_TURN
        if turn > MAX_TURN:
            turn = MAX_TURN
        cmd.angular.z = turn
        self.pub.publish(cmd)
        self.get_logger().info(f'angle {angle:+.1f}  speed {self.kf.v:+.1f}  turn {turn:+.2f}')


def main(args=None):
    rclpy.init(args=args)
    node = FollowKalman()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()