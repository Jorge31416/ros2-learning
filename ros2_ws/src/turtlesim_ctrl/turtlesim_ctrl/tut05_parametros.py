"""
TUTORIAL 05 — Parámetros
═══════════════════════════════════════════════════════════════════════════════
Conceptos:
  - Los parámetros permiten configurar un nodo sin recompilar
  - Se pueden cambiar en caliente desde otro terminal
  - Equivalen a variables de configuración externas al código

Ejecutar:
  Terminal 1: ros2 run turtlesim turtlesim_node
  Terminal 2: ros2 run turtlesim_ctrl tut05_parametros

Jugar con parámetros desde Terminal 3:
  # Ver parámetros del nodo
  ros2 param list /tut05_parametros

  # Leer un parámetro
  ros2 param get /tut05_parametros velocidad

  # Cambiar un parámetro en caliente
  ros2 param set /tut05_parametros velocidad 3.0
  ros2 param set /tut05_parametros radio 0.5
  ros2 param set /tut05_parametros activo false

Lanzar con parámetros personalizados desde línea de comandos:
  ros2 run turtlesim_ctrl tut05_parametros --ros-args -p velocidad:=2.5 -p radio:=1.0
═══════════════════════════════════════════════════════════════════════════════
"""

import math
import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult
from geometry_msgs.msg import Twist


class TortugaConfigurable(Node):
    """
    Los parámetros se declaran en __init__ con un valor por defecto.
    Después se pueden leer, modificar y observar cambios.

    Tipos soportados: bool, int, float, str, list
    """

    def __init__(self):
        super().__init__('tut05_parametros')

        # Declarar parámetros con nombre, valor por defecto y descripción
        self.declare_parameter('velocidad', 1.5)
        self.declare_parameter('radio', 2.0)
        self.declare_parameter('activo', True)

        # Leer los valores iniciales
        self._leer_parametros()

        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self._mover)

        # Registrar callback para detectar cambios de parámetros en caliente
        self.add_on_set_parameters_callback(self._al_cambiar_parametro)

        self.get_logger().info(
            f'Tutorial 05 iniciado — '
            f'velocidad={self.velocidad}  radio={self.radio}  '
            f'activo={self.activo}'
        )
        self.get_logger().info(
            'Prueba: ros2 param set /tut05_parametros velocidad 3.0'
        )

    def _leer_parametros(self):
        """Lee los valores actuales de los parámetros a atributos locales."""
        self.velocidad = self.get_parameter('velocidad').value
        self.radio = self.get_parameter('radio').value
        self.activo = self.get_parameter('activo').value

    def _al_cambiar_parametro(self, params):
        """
        Se ejecuta cuando alguien cambia un parámetro desde fuera.
        Debe devolver SetParametersResult indicando si el cambio es válido.
        """
        for p in params:
            if p.name == 'velocidad' and p.value < 0:
                return SetParametersResult(
                    successful=False,
                    reason='La velocidad no puede ser negativa'
                )

        # Actualizar atributos con los nuevos valores
        self._leer_parametros()
        self.get_logger().info(
            f'Parámetros actualizados — '
            f'velocidad={self.velocidad}  radio={self.radio}  '
            f'activo={self.activo}'
        )
        return SetParametersResult(successful=True)

    def _mover(self):
        if not self.activo:
            # Publicar velocidad cero para parar
            self.pub.publish(Twist())
            return

        # Movimiento circular: v = velocidad, w = v / radio
        msg = Twist()
        msg.linear.x = self.velocidad
        msg.angular.z = self.velocidad / self.radio if self.radio > 0 else 0.0
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    nodo = TortugaConfigurable()
    try:
        rclpy.spin(nodo)
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
