import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class PersonPublisher(Node):
    def __init__(self):
        super().__init__("person_publisher")
        self.publisher = self.create_publisher(Float32, "person_position", 10)
        self.timer = self.create_timer(0.1, self.publish_position)
        self.step = 0.02
        self.position = 0.5

    def publish_position(self):
        self.position += self.step
        if self.position >= 1.0 or self.position <= 0.0:
            self.step *= -1
        msg = Float32()
        if abs(self.position) < 0.001:
            self.position = 0.0
        msg.data = abs(self.position)
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data:.2f}')

def main(args=None):
    rclpy.init(args=args)
    person_publisher = PersonPublisher()
    rclpy.spin(person_publisher)
    person_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()