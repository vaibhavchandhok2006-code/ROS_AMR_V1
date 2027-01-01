
import os

from ament_index_python.packages import get_package_share_directory
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

from launch import LaunchDescription
from launch.substitutions import Command, LaunchConfiguration
from launch.actions import (
    DeclareLaunchArgument,
    IncludeLaunchDescription,
    RegisterEventHandler,
    ExecuteProcess
)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    pkg_share = get_package_share_directory('wheeled_robot')
    xacro_file = os.path.join(
        pkg_share, 'urdf', 'wheeled_robot.urdf.xacro'
    )

    fixed = LaunchConfiguration('fixed')

    robot_description = ParameterValue(
        Command(['xacro ', xacro_file, ' fixed:=', fixed]),
        value_type=str
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('gazebo_ros'),
                'launch',
                'gazebo.launch.py'
            )
        ),
        launch_arguments={'world': PathJoinSubstitution([FindPackageShare('wheeled_robot'),
        'config','walls.world']),'use_sim_time':'true'}.items(),
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': robot_description,
            'use_sim_time': True
        }],
        output='screen'
    )

    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-topic', 'robot_description',
            '-entity', 'my_robot',
            '-z', '0.7'
        ],
        output='screen'
    )

    joint_state_broadcaster = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster']
    )

    diff_drive_base_controller = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['diff_drive_base_controller']
    )

    start_controllers = RegisterEventHandler(
        OnProcessExit(
            target_action=spawn_robot,
            on_exit=[
                joint_state_broadcaster,
                diff_drive_base_controller
            ]
        )
    )

    plotjuggler = ExecuteProcess(
        cmd=['ros2', 'run', 'plotjuggler', 'plotjuggler'],
        output='screen'
    )

    slam_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('slam_toolbox'), 'launch', 'online_async_launch.py'
            ])
        ),
        launch_arguments={
            'slam_params_file': PathJoinSubstitution([
                FindPackageShare('wheeled_robot'), 'config', 'mapper_params_online_async.yaml'
            ]),
            'use_sim_time': 'true'
        }.items()
    )

    rviz_node = Node(
    package='rviz2',
    executable='rviz2',
    name='rviz2',
    output='screen',
    arguments=['-d', PathJoinSubstitution([
        FindPackageShare('wheeled_robot'), 'config', 'config.rviz'
    ])],
    parameters=[{'use_sim_time': True}]
    )


    return LaunchDescription([
        DeclareLaunchArgument(
            'fixed',
            default_value='true',
            description='true = body bolted in the air, false = free robot'
        ),
        gazebo,
        robot_state_publisher,
        spawn_robot,
        start_controllers,
        plotjuggler,
        rviz_node,
        slam_launch
    ])
