import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from std_msgs.msg import Float32, Float64

FOV = 60.0
START = 0.0
SPEED = 8.0

class PersonSim(Node):
    def __init__(self):
        super().__init__('person_sim')
        self.person = None
        self.create_subscription(Float64, '/mavros/global_position/compass_hdg', self.on_heading, qos_profile_sensor_data)
        self.pub = self.create_publisher(Float32, 'person_position', 10)
        self.n = 0
        self.total = 0.0

    def on_heading(self, msg):
        heading = msg.data
        if self.person is None:
            self.person = heading + START

        angle = self.person - heading
        angle = (angle + 180) % 360 - 180
        self.person += SPEED / 4
        self.n += 1
        self.total += abs(angle)
        self.get_logger().info(f'Average error = {self.total/self.n:.1f}')

        if self.n % 24 >= 18:
            self.get_logger().warn('Hidden')
            return
        
        position = 0.5 + angle / FOV
        if position < 0 or position > 1:
            self.get_logger().info('Out of view')
            return
        self.pub.publish(Float32(data=position))
        self.get_logger().info(f'angle {angle:.1f} -> position {position:.2f}')

def main(args=None):
    rclpy.init(args=args)
    person_sim = PersonSim()
    rclpy.spin(person_sim)
    person_sim.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()