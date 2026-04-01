import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

class Spiral(Node):
    def __init__(self):
        super().__init__('spiral_drawer')

        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        # High frequency (≥ 20 Hz)
        self.dt = 0.05
        self.timer = self.create_timer(self.dt, self.update)

        # Parameters
        self.v = 1.5            # constant forward speed
        self.r = 0.5            # initial radius (IMPORTANT: not 0)
        self.k = 0.2            # how fast spiral expands

        self.theta = 0.0        # track angle

    def update(self):
        msg = Twist()

        # Update angle
        self.theta += self.dt

        # Update radius (r = r0 + kθ)
        self.r = 0.5 + self.k * self.theta

        # Compute angular velocity
        msg.linear.x = self.v
        msg.angular.z = self.v / self.r

        self.pub.publish(msg)

        # Stop after ~3 loops (3 * 2π radians)
        if self.theta >= 6 * math.pi:
            self.get_logger().info("Spiral complete")
            self.destroy_node()

def main():
    rclpy.init()
    node = Spiral()
    rclpy.spin(node)
    rclpy.shutdown()
