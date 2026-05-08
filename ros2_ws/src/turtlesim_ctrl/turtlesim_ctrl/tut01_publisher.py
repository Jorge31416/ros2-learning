"""
TUTORIAL 01 — Publisher básico
═══════════════════════════════════════════════════════════════════════════════
Conceptos:
  - Qué es un topic y un publisher
  - Cómo crear un nodo mínimo
  - Cómo publicar mensajes con un timer

Ejecutar:
  ros2 run turtlesim_ctrl tut01_publisher

Ver los mensajes en otro terminal:
  ros2 topic echo /turtle1/cmd_vel
═══════════════════════════════════════════════════════════════════════════════
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class PublisherBasico(Node):
    """
    Un TOPIC es como un canal de radio:
      - El PUBLISHER emite (este nodo)
      - Los SUBSCRIBERS escuchan (turtlesim en este caso)

    El topic '/turtle1/cmd_vel' acepta mensajes de tipo Twist:
      - linear.x  → velocidad hacia adelante (m/s)
      - angular.z → velocidad de giro (rad/s)
    """

    def __init__(self):
        # Nombre del nodo tal como aparecerá en 'ros2 node list'
        super().__init__('tut01_publisher')

        # create_publisher(TipoMensaje, nombre_topic, tamaño_cola)
        # La cola guarda mensajes si el subscriber va lento
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        # El timer llama a _publicar() cada 0.5 segundos
        self.timer = self.create_timer(0.5, self._publicar)

        self.contador = 0
        self.get_logger().info('Tutorial 01 iniciado — mira la tortuga moverse')

    def _publicar(self):
        msg = Twist()

        # Cada 10 publicaciones cambiamos de dirección
        if (self.contador // 10) % 2 == 0:
            msg.linear.x = 2.0   # adelante
            msg.angular.z = 0.0
        else:
            msg.linear.x = 0.0
            msg.angular.z = 1.5  # girar

        self.pub.publish(msg)
        self.contador += 1

        # El logger tiene niveles: debug, info, warn, error
        self.get_logger().info(
            f'Publicación #{self.contador} — '
            f'linear={msg.linear.x:.1f}  angular={msg.angular.z:.1f}'
        )


def main(args=None):
    rclpy.init(args=args)
    nodo = PublisherBasico()
    try:
        # spin() mantiene el nodo vivo y procesa callbacks (timers, etc.)
        rclpy.spin(nodo)
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
