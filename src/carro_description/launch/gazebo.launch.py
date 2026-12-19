"""Simulación del carro Ackermann con cámara RGB-D y lidar en Gazebo Harmonic.

Uso:
  ros2 launch carro_description gazebo.launch.py                  # Gazebo + bridge
  ros2 launch carro_description gazebo.launch.py rviz:=true       # además RViz2
  ros2 launch carro_description gazebo.launch.py topicos:=isaac   # /rgb, /depth, /camera_info, /depth_pcl
  ros2 launch carro_description gazebo.launch.py gui:=false       # sin ventana de Gazebo (solo servidor)

Argumentos: world, rviz, gui, topicos (camera|isaac), x, y, yaw.
Nodos: Gazebo, ros_gz_bridge, corregir_frame_nube, robot_state_publisher, create y RViz2.
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (AppendEnvironmentVariable, DeclareLaunchArgument,
                            IncludeLaunchDescription, OpaqueFunction)
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def _gazebo_y_bridge(context):
    pkg_share = get_package_share_directory('carro_description')
    pkg_ros_gz_sim = get_package_share_directory('ros_gz_sim')

    world = LaunchConfiguration('world').perform(context)
    gui = LaunchConfiguration('gui').perform(context).lower() in ('true', '1')
    topicos = LaunchConfiguration('topicos').perform(context)

    # -r: arranca corriendo (sin Play). -s: solo servidor (sin ventana).
    # Comillas en la ruta: la carpeta del proyecto tiene espacios.
    gz_args = f'-r -v 3 "{world}"' if gui else f'-r -s -v 3 "{world}"'
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim, 'launch', 'gz_sim.launch.py')),
        launch_arguments={'gz_args': gz_args, 'on_exit_shutdown': 'true'}.items(),
    )

    bridge_file = {
        'camera': 'ros_gz_bridge.yaml',
        'isaac': 'ros_gz_bridge_isaac.yaml',
    }.get(topicos)
    if bridge_file is None:
        raise RuntimeError(f"topicos:='{topicos}' no válido. Usa camera o isaac.")

    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='ros_gz_bridge',
        parameters=[{
            'config_file': os.path.join(pkg_share, 'config', bridge_file),
            'use_sim_time': True,
        }],
        output='screen',
    )

    # El rgbd_camera de Gazebo etiqueta la nube como camera_link_optical, pero sus
    # puntos vienen con X adelante y Z arriba (convención de camera_link). Este nodo
    # la republica con frame_id = camera_link para que RViz2 y Nav2 la vean bien.
    nube = Node(
        package='carro_description',
        executable='corregir_frame_nube.py',
        parameters=[{
            'entrada': '/camera/points_gz',
            'salida': '/camera/points' if topicos == 'camera' else '/depth_pcl',
            'frame': 'camera_link',
            'use_sim_time': True,
        }],
        output='screen',
    )
    return [gazebo, bridge, nube]


def generate_launch_description():
    pkg_share = get_package_share_directory('carro_description')

    world_arg = DeclareLaunchArgument(
        'world', default_value=os.path.join(pkg_share, 'worlds', 'interior.sdf'),
        description='Ruta del mundo .sdf')
    rviz_arg = DeclareLaunchArgument('rviz', default_value='false',
                                     description='Abrir RViz2')
    gui_arg = DeclareLaunchArgument('gui', default_value='true',
                                    description='Mostrar la ventana de Gazebo')
    topicos_arg = DeclareLaunchArgument(
        'topicos', default_value='camera',
        description="Nombres de los temas de la cámara: 'camera' (/camera/...) "
                    "o 'isaac' (/rgb, /depth, /camera_info, /depth_pcl)")
    x_arg = DeclareLaunchArgument('x', default_value='0.0')
    y_arg = DeclareLaunchArgument('y', default_value='0.0')
    yaw_arg = DeclareLaunchArgument('yaw', default_value='0.0')

    # Gazebo convierte package://carro_description/... en model://carro_description/...
    # y lo busca en GZ_SIM_RESOURCE_PATH: se agrega la carpeta share/ del paquete.
    resource_path = AppendEnvironmentVariable(
        'GZ_SIM_RESOURCE_PATH', os.path.dirname(pkg_share))

    xacro_file = os.path.join(pkg_share, 'urdf', 'carro.urdf.xacro')
    robot_description = ParameterValue(Command(['xacro "', xacro_file, '"']), value_type=str)

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description, 'use_sim_time': True}],
    )

    # Ruedas de radio 0.06 con centro en z=0 de base_link: se aparece a 0.08 m.
    spawn = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'carro',
            '-x', LaunchConfiguration('x'),
            '-y', LaunchConfiguration('y'),
            '-z', '0.08',
            '-Y', LaunchConfiguration('yaw'),
        ],
        output='screen',
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', os.path.join(pkg_share, 'rviz', 'gazebo.rviz')],
        parameters=[{'use_sim_time': True}],
        condition=IfCondition(LaunchConfiguration('rviz')),
        output='screen',
    )

    return LaunchDescription([
        world_arg, rviz_arg, gui_arg, topicos_arg, x_arg, y_arg, yaw_arg,
        resource_path,
        OpaqueFunction(function=_gazebo_y_bridge),
        robot_state_publisher,
        spawn,
        rviz,
    ])
