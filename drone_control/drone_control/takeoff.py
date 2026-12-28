import rclpy
from rclpy.node import Node
from mavros_msgs.msg import State
from mavros_msgs.srv import CommandBool, SetMode, CommandTOL

class Takeoff(Node):
    def __init__(self):
        super().__init__("takeoff")
        self.state = State()
        self.done = False
        self.create_subscription(State, '/mavros/state', self.on_state, 10)
        self.mode_client = self.create_client(SetMode, '/mavros/set_mode')
        self.arm_client = self.create_client(CommandBool, '/mavros/cmd/arming')
        self.takeoff_client = self.create_client(CommandTOL, '/mavros/cmd/takeoff')
        self.create_timer(1.0, self.step)
   
    def on_state(self, msg):
        self.state = msg

    def step(self):
        if self.done or not self.state.connected:
            return
        if self.state.mode != "GUIDED":
            self.get_logger().info("Setting mode to GUIDED")
            req = SetMode.Request()
            req.custom_mode = "GUIDED"
            self.mode_client.call_async(req)
        elif not self.state.armed:
            self.get_logger().info("Setting mode to GUIDED")
            req = CommandBool.Request()
            req.value = True
            self.arm_client.call_async(req)
        else:
            self.get_logger().info("Taking off")
            req = CommandTOL.Request()
            req.altitude = 10.0
            self.takeoff_client.call_async(req)
            self.done = True

def main(args=None):
    rclpy.init(args=args)
    takeoff = Takeoff()
    rclpy.spin(takeoff)
    takeoff.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main() 