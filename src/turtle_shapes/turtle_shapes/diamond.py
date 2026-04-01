import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

class Diamond(Node):
    def __init__(self):
        super().__init__('diamond_drawer')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        self.timer = self.create_timer(0.1, self.update)

        self.state = 0
        self.time_elapsed = 0.0

        self.linear_speed = 1.0
        self.angular_speed = 1.0

        self.side_time = 2.0  # adjust
        self.turn_time = (math.pi/2) / self.angular_speed

    def update(self):
        msg = Twist()
        self.time_elapsed += 0.1

        if self.state % 2 == 0:
            # move forward
            msg.linear.x = self.linear_speed
            if self.time_elapsed >= self.side_time:
                self.state += 1
                self.time_elapsed = 0.0

        else:
            # turn
            msg.angular.z = self.angular_speed
            if self.time_elapsed >= self.turn_time:
                self.state += 1
                self.time_elapsed = 0.0

        self.pub.publish(msg)

def main():
    rclpy.init()
    node = Diamond()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
