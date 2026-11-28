import math
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from std_srvs.srv import Empty


class YildizCizici(Node):
    def __init__(self):
        super().__init__('yildiz_cizici')
        self.declare_parameter('kenar', 4.0)
        self.kenar = float(self.get_parameter('kenar').value)

        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_cb, 10)
        self.clear_client = self.create_client(Empty, '/clear')
        self.pose = None

    def pose_cb(self, msg):
        self.pose = msg

    def bekle_pose(self):
        while self.pose is None and rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.05)

    def ekrani_temizle(self):
        self.clear_client.wait_for_service(timeout_sec=2.0)
        future = self.clear_client.call_async(Empty.Request())
        rclpy.spin_until_future_complete(self, future)

    def dur(self):
        self.pub.publish(Twist())
        time.sleep(0.15)

    def don_aciya(self, hedef_theta):
        self.bekle_pose()
        msg = Twist()
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            fark = math.atan2(math.sin(hedef_theta - self.pose.theta),
                              math.cos(hedef_theta - self.pose.theta))
            if abs(fark) < 0.005:
                break
            msg.angular.z = max(0.25, min(2.0, abs(fark) * 3.0)) * (1.0 if fark > 0 else -1.0)
            self.pub.publish(msg)
        self.dur()

    def ileri_git(self, mesafe):
        self.bekle_pose()
        x0, y0 = self.pose.x, self.pose.y
        msg = Twist()
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            kalan = mesafe - math.hypot(self.pose.x - x0, self.pose.y - y0)
            if kalan <= 0.01:
                break
            msg.linear.x = max(0.25, min(2.0, kalan * 2.5))
            self.pub.publish(msg)
        self.dur()

    def go_to_goal(self, gx, gy):
        self.bekle_pose()
        self.don_aciya(math.atan2(gy - self.pose.y, gx - self.pose.x))
        self.ileri_git(math.hypot(gx - self.pose.x, gy - self.pose.y))
        self.don_aciya(0.0)

    def yildiz_ciz(self):
        self.go_to_goal(3.5, 6.2)

        self.ekrani_temizle()

        aci = 0.0
        for _ in range(5):
            self.ileri_git(self.kenar)
            aci -= math.radians(144.0)
            self.don_aciya(aci)

        self.get_logger().info('Ortalı ve düzgün yıldız çizildi!')


def main(args=None):
    rclpy.init(args=args)
    node = YildizCizici()
    node.yildiz_ciz()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
