"""
TUTORIAL 03 — Publisher + Subscriber en el mismo nodo
═══════════════════════════════════════════════════════════════════════════════
Conceptos:
  - Un nodo puede tener publishers Y subscribers a la vez
  - Guardar estado entre callbacks con atributos de instancia
  - Lógica reactiva: actuar en función de lo que se recibe

Lo que hace este nodo:
  Lee la posición de la tortuga y la controla para que rebote
  en los bordes del canvas en lugar de salirse.

Ejecutar:
  Terminal 1: ros2 run turtlesim turtlesim_node
  Terminal 2: ros2 run turtlesim_ctrl tut03_pub_sub
═══════════════════════════════════════════════════════════════════════════════
"""

import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose


# Límites del canvas de turtlesim
LIMITE_MIN = 1.0
LIMITE_MAX = 10.0


class TortugaRebotadora(Node):
    """
    Patrón habitual en ROS2:
      1. Subscriber guarda el estado del mundo (pose actual)
      2. Timer lee ese estado y decide qué publicar
      3. Publisher envía la decisión

    Separar la lectura (subscriber) de la escritura (publisher + timer)
    hace el código más claro y fácil de depurar.
    """

    def __init__(self):
        super().__init__('tut03_pub_sub')

        # Estado interno del nodo
        self.pose_actual = None   # se rellena cuando llega el primer mensaje
        self.girando = False

        # Publisher de velocidades
        self.pub_vel = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        # Subscriber de posición
        self.sub_pose = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self._actualizar_pose,
            10
        )

        # Timer de control: decide qué hacer cada 100ms
        self.timer = self.create_timer(0.1, self._controlar)

        self.get_logger().info('Tutorial 03 iniciado — tortuga rebotadora')

    def _actualizar_pose(self, msg: Pose):
        """Callback del subscriber: solo guarda la pose, no hace más."""
        self.pose_actual = msg

    def _controlar(self):
        """Callback del timer: lee la pose guardada y decide la velocidad."""
        if self.pose_actual is None:
            return  # todavía no hemos recibido ninguna pose

        cerca_del_borde = (
            self.pose_actual.x < LIMITE_MIN
            or self.pose_actual.x > LIMITE_MAX
            or self.pose_actual.y < LIMITE_MIN
            or self.pose_actual.y > LIMITE_MAX
        )

        msg = Twist()

        if cerca_del_borde and not self.girando:
            # Iniciar giro de 180°
            self.girando = True
            self.get_logger().warn(
                f'Borde detectado en ({self.pose_actual.x:.1f}, '
                f'{self.pose_actual.y:.1f}) — girando'
            )

        if self.girando:
            msg.linear.x = 0.5
            msg.angular.z = 2.0
            # Dejar de girar cuando llevamos suficiente ángulo
            # (simplificación: usamos velocidad y tiempo implícito)
            if not cerca_del_borde:
                self.girando = False
        else:
            msg.linear.x = 2.0
            msg.angular.z = 0.0

        self.pub_vel.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    nodo = TortugaRebotadora()
    try:
        rclpy.spin(nodo)
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
