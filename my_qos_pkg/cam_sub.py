import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
from cv_bridge import CvBridge
import cv2

class CamSubscriber(Node):
    def __init__(self):
        super().__init__('cam_subscriber')

        # Pub과 일치하는 QoS 설정
        cam_qos_profile = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=1
        )

        self.subscription = self.create_subscription(
            Image, '/image_raw', self.listener_callback, qos_profile=cam_qos_profile
        )
        self.bridge = CvBridge()
        cv2.namedWindow("TurtleBot Camera View", cv2.WINDOW_NORMAL)

    def listener_callback(self, msg):
        # 받은 영상 표시
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        cv2.imshow("TurtleBot Camera View", frame)
        cv2.waitKey(1)

def main(args=None):
    rclpy.init(args=args)
    node = CamSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()