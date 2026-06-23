import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    pkg_share = get_package_share_directory('hanh_description')
    urdf_file = os.path.join(pkg_share, 'urdf', 'hanh.urdf')

    with open(urdf_file, 'r') as infp:
        robot_desc =  infp.read()
    return LaunchDescription([
         Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen',
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', '$(find-pkg-share NAME_description)/config/config.rviz']
        )
    ])

