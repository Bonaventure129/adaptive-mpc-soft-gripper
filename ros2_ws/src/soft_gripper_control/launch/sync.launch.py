from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    package = "soft_gripper_control"
    return LaunchDescription([
        Node(package=package, executable=name, output="screen")
        for name in ("sofa_bridge", "pressure_controller", "dashboard")
    ])
