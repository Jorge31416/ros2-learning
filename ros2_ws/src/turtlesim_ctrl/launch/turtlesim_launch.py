from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """Arranca turtlesim y el nodo de control juntos."""
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim',
        ),
        Node(
            package='turtlesim_ctrl',
            executable='move_turtle',
            name='move_turtle',
        ),
    ])
