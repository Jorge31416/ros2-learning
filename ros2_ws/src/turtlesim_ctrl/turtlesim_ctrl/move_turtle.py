import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class MoveTurtle(Node):
    """Nodo que publica velocidades para mover la tortuga en círculos."""

    def __init__(self):
        super().__init__('move_turtle')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.5, self._tick)
        self.get_logger().info('Nodo move_turtle iniciado — ¡a moverse!')

    def _tick(self):
        msg = Twist()
        msg.linear.x = 1.0   # m/s hacia adelante
        msg.angular.z = 0.5  # rad/s girando
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = MoveTurtle()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
