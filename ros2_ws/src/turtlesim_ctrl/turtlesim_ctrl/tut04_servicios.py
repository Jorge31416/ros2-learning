"""
TUTORIAL 04 — Servicios (Services)
═══════════════════════════════════════════════════════════════════════════════
Conceptos:
  - Diferencia entre topics y servicios
  - Cómo llamar a un servicio de forma síncrona
  - Servicios de turtlesim: reset, clear, spawn, kill

Topics vs Servicios:
  TOPIC   → flujo continuo, sin respuesta (publicar / suscribir)
  SERVICIO → petición puntual con respuesta (llamada / resultado)
           → como una función remota: envías argumentos, recibes resultado

NOTA sobre spin_until_future_complete:
  Solo funciona si el nodo NO está ya dentro de spin().
  Por eso la demo se ejecuta en main() antes de llamar a spin(),
  no desde un timer callback.

Ver servicios disponibles:
  ros2 service list
  ros2 service type /reset
  ros2 service call /reset std_srvs/srv/Empty

Ejecutar:
  Terminal 1: ros2 run turtlesim turtlesim_node
  Terminal 2: ros2 run turtlesim_ctrl tut04_servicios
═══════════════════════════════════════════════════════════════════════════════
"""

import time
import rclpy
from rclpy.node import Node
from std_srvs.srv import Empty
from turtlesim.srv import Spawn, Kill, TeleportAbsolute


class ClienteServicios(Node):
    """
    Un SERVICE CLIENT envía una petición y espera la respuesta.
    El servidor (turtlesim en este caso) procesa y responde.

    Tipos de servicio usados:
      std_srvs/Empty             → sin argumentos ni respuesta (reset, clear)
      turtlesim/Spawn            → crea una tortuga nueva en x,y con nombre
      turtlesim/Kill             → elimina una tortuga por nombre
      turtlesim/TeleportAbsolute → mueve la tortuga a una posición exacta
    """

    def __init__(self):
        super().__init__('tut04_servicios')

        self.cli_clear    = self.create_client(Empty,             '/clear')
        self.cli_spawn    = self.create_client(Spawn,             '/spawn')
        self.cli_kill     = self.create_client(Kill,              '/kill')
        self.cli_teleport = self.create_client(TeleportAbsolute,  '/turtle1/teleport_absolute')

        self.get_logger().info('Esperando servicios...')
        for cli in [self.cli_clear, self.cli_spawn, self.cli_kill, self.cli_teleport]:
            cli.wait_for_service(timeout_sec=5.0)
        self.get_logger().info('Servicios listos')

    def llamar(self, cliente, request):
        """
        Llama a un servicio y bloquea hasta recibir la respuesta.

        Importante: este método solo funciona correctamente llamado
        desde FUERA de spin() — por ejemplo, desde main() de forma
        secuencial. Si lo llamas dentro de un callback (timer, subscriber)
        se produce un deadlock porque spin() ya está procesando.
        """
        future = cliente.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        return future.result()

    def demo(self):
        """Secuencia de llamadas a servicios, ejecutada desde main()."""

        # 1. Teletransportar la tortuga al centro
        self.get_logger().info('Paso 1: teletransportando al centro...')
        req = TeleportAbsolute.Request()
        req.x = 5.5
        req.y = 5.5
        req.theta = 0.0
        self.llamar(self.cli_teleport, req)

        # 2. Limpiar el rastro
        self.get_logger().info('Paso 2: limpiando rastro...')
        self.llamar(self.cli_clear, Empty.Request())

        # 3. Crear una segunda tortuga
        self.get_logger().info('Paso 3: creando segunda tortuga...')
        req = Spawn.Request()
        req.x = 2.0
        req.y = 2.0
        req.theta = 1.57  # 90 grados en radianes
        req.name = 'tortuga2'
        resultado = self.llamar(self.cli_spawn, req)
        self.get_logger().info(f'Tortuga creada: {resultado.name}')

        # 4. Esperar 3 segundos y eliminarla
        self.get_logger().info('Esperando 3 segundos...')
        time.sleep(3.0)

        self.get_logger().info('Paso 4: eliminando tortuga2...')
        req = Kill.Request()
        req.name = 'tortuga2'
        self.llamar(self.cli_kill, req)

        self.get_logger().info('Demo completada')


def main(args=None):
    rclpy.init(args=args)
    nodo = ClienteServicios()
    try:
        # La demo se ejecuta aquí, de forma secuencial, ANTES de spin()
        # Así spin_until_future_complete puede funcionar sin deadlock
        nodo.demo()
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
