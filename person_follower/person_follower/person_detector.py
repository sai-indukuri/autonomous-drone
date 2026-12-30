import os
import cv2
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from ultralytics import YOLO

VIDEO = os.path.expanduser('~/vision/me_walking.mov')
MODEL = os.path.expanduser('~/yolo11n.pt')

class PersonDetector(Node):
    def __init__(self):
        super().__init__('person_detector')
        self.model = YOLO(MODEL)
        self.cap = cv2.VideoCapture(VIDEO)
        if not self.cap.isOpened():
            raise RuntimeError(f'Could not open video: {VIDEO}')
        self.pub = self.create_publisher(Float32, 'person_position', 10)
        self.create_timer(0.1, self.step)
        self.get_logger().info('Detector ready')

    def step(self):
        self.get_logger().info('Reading an image')
        ok, frame = self.cap.read()
        if not ok:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            return
        width = frame.shape[1]
        results = self.model(frame, classes=[0], verbose=False)
        result = results[0]
        boxes = result.boxes
        if len(boxes) == 0:
            self.get_logger().warn('No person')
            return
        x1, y1, x2, y2 = boxes[0].xyxy[0].tolist()

        mid = (x2+x1)/2
        position = mid/(width)
        msg = Float32()
        msg.data = position
        self.pub.publish(msg)
        self.get_logger().info(f"Direction: {position:.2f}")

def main(args=None):
    rclpy.init(args=args)
    node = PersonDetector()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()