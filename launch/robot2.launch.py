"""Launch file for robot2 system."""

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    robot_name_arg = DeclareLaunchArgument(
        'robot_name',
        default_value='robot2',
        description='Name of the robot'
    )

    robot2_node = Node(
        package='robot2_main',
        executable='robot2_node.py',
        name='robot2_node',
        parameters=[{
            'robot_name': LaunchConfiguration('robot_name')
        }],
        output='screen'
    )

    sensor_node = Node(
        package='robot2_main',
        executable='sensor_node.py',
        name='sensor_node',
        parameters=[{
            'publish_rate': 10.0,
            'num_sensors': 8
        }],
        output='screen'
    )

    return LaunchDescription([
        robot_name_arg,
        robot2_node,
        sensor_node,
    ])
