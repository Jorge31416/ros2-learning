"""Script rápido para comprobar que rclpy es accesible desde el venv."""
import rclpy

rclpy.init()
node = rclpy.create_node('hello_ros2')
node.get_logger().info('¡Hola desde el venv!')
node.destroy_node()
rclpy.shutdown()
