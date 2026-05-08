"""
TUTORIAL 02 — Subscriber
═══════════════════════════════════════════════════════════════════════════════
Conceptos:
  - Cómo suscribirse a un topic para recibir datos
  - El tipo de mensaje Pose (posición + orientación)
  - Callback: función que se ejecuta al llegar un mensaje

Ejecutar (necesita turtlesim corriendo):
  Terminal 1: ros2 run turtlesim turtlesim_node
  Terminal 2: ros2 run turtlesim_ctrl tut02_subscriber

Ver qué topics existen:
  ros2 topic list

Ver el tipo de un topic:
  ros2 topic info /turtle1/pose
═══════════════════════════════════════════════════════════════════════════════
"""

import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose  # mensaje específico de turtlesim


class SubscriberBasico(Node):
    """
    Un SUBSCRIBER escucha un topic y ejecuta un CALLBACK
    cada vez que llega un mensaje nuevo.

    El topic '/turtle1/pose' publica continuamente la posición
    de la tortuga con el tipo turtlesim/Pose:
      - x, y       → posición en el plano (0.0 a 11.0)
      - theta      → ángulo en radianes
      - linear_velocity, angular_velocity → velocidades actuales
    """

    def __init__(self):
        super().__init__('tut02_subscriber')

        # create_subscription(TipoMensaje, topic, callback, cola)
        self.sub = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self._callback_pose,   # se llama con cada mensaje nuevo
            10
        )

        self.get_logger().info(
            'Tutorial 02 iniciado — leyendo posición de la tortuga'
        )

    def _callback_pose(self, msg: Pose):
        """
        Este método se ejecuta automáticamente con cada mensaje.
        msg contiene todos los campos del tipo Pose.
        """
        self.get_logger().info(
            f'Posición → x={msg.x:.2f}  y={msg.y:.2f}  '
            f'θ={msg.theta:.2f} rad'
        )

        # Detectar si la tortuga está cerca del borde (el canvas va de 0 a 11)
        margen = 1.5
        if msg.x < margen or msg.x > 11.0 - margen:
            self.get_logger().warn('⚠ Cerca del borde horizontal')
        if msg.y < margen or msg.y > 11.0 - margen:
            self.get_logger().warn('⚠ Cerca del borde vertical')


def main(args=None):
    rclpy.init(args=args)
    nodo = SubscriberBasico()
    try:
        rclpy.spin(nodo)
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
