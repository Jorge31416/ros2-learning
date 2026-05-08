# Bitácora de Aprendizaje — ROS2 Humble + Python

Registro de avances, experimentos, errores encontrados y lecciones aprendidas.

---

## Entorno

| Componente | Versión |
|---|---|
| OS | Windows 11 + WSL2 |
| Linux | Ubuntu 22.04 |
| ROS2 | Humble |
| Python | 3.10 |

---

## Sesión 1 — 2026-05-07

### Logros
- Instalado ROS2 Humble en WSL2 + Ubuntu 22.04
- Verificado turtlesim funcionando
- Creada estructura del proyecto en `C:\Users\jbi31\ros2_learning`
- Primer paquete ROS2 Python: `turtlesim_ctrl`
- Primer nodo `move_turtle`: publica `Twist` en `/turtle1/cmd_vel` → tortuga en círculos
- Workspace compilado con `colcon build` y nodo ejecutado con éxito

### Conceptos aprendidos
- **Workspace ROS2**: carpeta con `src/`, se compila con `colcon build`
- **Paquete ament_python**: un paquete ROS2 escrito en Python puro
- **Nodo**: unidad básica de ROS2, hereda de `rclpy.node.Node`
- **Publisher**: envía mensajes a un topic (`create_publisher`)
- **Timer**: ejecuta una función cada N segundos (`create_timer`)
- **Twist**: mensaje de velocidad lineal + angular (`geometry_msgs/Twist`)
- **`source install/setup.bash`**: necesario tras cada `colcon build` para que ROS2 encuentre los paquetes
- **venv con `--system-site-packages`**: permite usar `rclpy` dentro del entorno virtual

### Problemas encontrados
- `Package not found` → solución: faltaba `colcon build` + `source install/setup.bash`
- Error al crear venv → solución: `sudo apt install python3.10-venv`

### Próximos pasos
- [x] Aprender sobre Subscribers (recibir mensajes) → tut02
- [x] Leer la posición de la tortuga (`/turtle1/pose`) → tut02
- [x] Crear un nodo que haga algo en respuesta a la posición → tut03
- [x] Probar servicios ROS2 (Services) → tut04
- [ ] Probar parámetros en caliente → tut05
- [ ] Actions (siguiente nivel tras servicios)
- [ ] Crear un paquete nuevo desde cero

---

## Plantilla para nuevas sesiones

```
## Sesión N — YYYY-MM-DD

### Logros
-

### Conceptos aprendidos
-

### Problemas encontrados
-

### Próximos pasos
- [ ]
```
