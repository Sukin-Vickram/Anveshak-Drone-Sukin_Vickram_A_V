import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class AltitudePublisher(Node):
    def __init__(self):
        super().__init__('altitude_pub')

        # Publisher: topic '/altitude', queue depth 10
        self.publisher_ = self.create_publisher(Float32, '/altitude', 10)

        # 1 Hz → period = 1 second
        self.timer = self.create_timer(1.0, self.publish_altitude)

        self.altitude = 0.0  # initial altitude

    def publish_altitude(self):
        msg = Float32()
        msg.data = self.altitude  # Float32 contains a single float: .data

        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing altitude: {msg.data:.2f} m')

        # simulate climbing
        self.altitude += 0.5


def main(args=None):
    rclpy.init(args=args)
    node = AltitudePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
