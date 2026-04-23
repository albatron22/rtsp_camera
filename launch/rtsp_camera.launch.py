from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    
    config_path = os.path.join(
        get_package_share_directory('rtsp_camera'),
        'config',
        'params.yaml'
    )
    return LaunchDescription([
        Node(
            package='rtsp_camera',
            executable='rtsp_camera_node',
            name='rtsp_camera_node',
            output='screen',
            parameters=[config_path],
        )
    ])