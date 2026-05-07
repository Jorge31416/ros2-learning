# ROS2 Learning

Proyecto de aprendizaje de ROS2 Humble con Python en WSL + Ubuntu 22.04.

## Primer uso (una sola vez)

```bash
# 1. Fuente de ROS2 (o añádelo a tu ~/.bashrc)
source /opt/ros/humble/setup.bash

# 2. Instalar dependencias de build
sudo apt install python3-colcon-common-extensions -y

# 3. Compilar el workspace
cd ros2_ws
colcon build
source install/setup.bash
```

## Flujo de trabajo diario

```bash
source /opt/ros/humble/setup.bash
source ros2_ws/install/setup.bash
source .venv/bin/activate
```

## Ejecutar el primer ejemplo

**Opción A — dos terminales separadas:**
```bash
# Terminal 1
ros2 run turtlesim turtlesim_node

# Terminal 2
ros2 run turtlesim_ctrl move_turtle
```

**Opción B — launch file (arranca los dos a la vez):**
```bash
ros2 launch turtlesim_ctrl turtlesim_launch.py
```

## Abrir en VS Code desde WSL

```bash
cd /mnt/c/Users/jbi31/ros2_learning
code .
```

## Estructura

```
ros2_learning/
├── .venv/                        # Entorno virtual Python
├── .vscode/settings.json         # Configuración VS Code
├── ros2_ws/
│   └── src/
│       └── turtlesim_ctrl/       # Paquete ROS2 (ament_python)
│           ├── turtlesim_ctrl/
│           │   └── move_turtle.py  # Primer nodo
│           ├── launch/
│           │   └── turtlesim_launch.py
│           ├── package.xml
│           ├── setup.py
│           └── setup.cfg
└── scripts/                      # Scripts sueltos para experimentar
```
