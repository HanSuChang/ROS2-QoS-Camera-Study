import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
from cv_bridge import CvBridge
import cv2

class CamPublisher(Node):
    def __init__(self):
        super().__init__('cam_publisher')
        
        
        cam_qos_profile = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=1
        )

        self.publisher_ = self.create_publisher(Image, '/image_raw', qos_profile=cam_qos_profile)
        self.timer = self.create_timer(0.1, self.timer_callback) # 10Hz
        self.bridge = CvBridge()
        
        # 카메라 장치 열기 (0번은 기본 카메라)
        self.cap = cv2.VideoCapture(0)
        
        if not self.cap.isOpened():
            self.get_logger().error('카메라를 열 수 없습니다')
        else:
            self.get_logger().info('터틀봇 카메라 구동 시작 (Best Effort)')

    def timer_callback(self):
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            
            # ROS 메시지로 변환하여 발행
            msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
            self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = CamPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.cap.release()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()