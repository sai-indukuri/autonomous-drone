import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class PersonSubscriber(Node):
    def __init__(self):
        super().__init__("person_subscriber")
        self.subscription = self.create_subscription(Float32, "person_position", self.person_position, 10)
        self.subscription

    def person_position(self, msg):
        dir = ""
        if msg.data < 0.4:
            dir = "LEFT"
        elif msg.data > 0.6:
            dir = "RIGHT"
        else:
            dir = "HOLD"
        self.get_logger().info(f"Turning: {dir}, given data: {msg.data:.2}")

def main(args=None):
    rclpy.init(args=args)
    person_subscriber = PersonSubscriber()
    rclpy.spin(person_subscriber)
    person_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()