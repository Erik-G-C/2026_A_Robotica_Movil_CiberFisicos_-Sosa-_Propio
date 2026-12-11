import os

from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.descriptions import ParameterValue


def generate_launch_description():

    gz_launch_path = os.path.join(get_package_share_path('ros_gz_sim'), 'launch')

    urdf_path = os.path.join(get_package_share_path('simple_diff_robot_description'),
                             'urdf', 'simple_diff_robot.urdf.xacro')

    rviz_config_path = os.path.join(get_package_share_path('simple_diff_robot_description'),
                                    'rviz', 'default_config.rviz')

    bridge_config_path = os.path.join(get_package_share_path('simple_diff_robot_gz_bringup'),
                                      'config', 'gz_bridge_config.yaml')

    # ---------------- Argumentos ----------------
    # world: por defecto empty.sdf (viene con Gazebo). La version anterior usaba
    # my_first_home.sdf, que no esta en el repo y hacia fallar el arranque.
    # Para usar otro mundo: world:=/ruta/absoluta/mi_mundo.sdf
    world_arg = DeclareLaunchArgument(
        'world', default_value='empty.sdf',
        description='Mundo SDF de Gazebo (nombre de recurso o ruta absoluta)')

    use_sim_time_arg = DeclareLaunchArgument(
        'use_sim_time', default_value='true',
        description='Usar el reloj de Gazebo (/clock)')

    use_rviz_arg = DeclareLaunchArgument(
        'use_rviz', default_value='true',
        description='Abrir RViz2')

    # odom existe en cuanto corre DiffDrive; map solo existe con SLAM/AMCL.
    fixed_frame_arg = DeclareLaunchArgument(
        'fixed_frame', default_value='odom',
        description='Fixed Frame de RViz (odom solo simulacion, map con SLAM/Nav2)')

    world = LaunchConfiguration('world')
    use_sim_time = LaunchConfiguration('use_sim_time')
    use_rviz = LaunchConfiguration('use_rviz')
    fixed_frame = LaunchConfiguration('fixed_frame')

    robot_description = ParameterValue(Command(['xacro ', urdf_path]), value_type=str)

    # ---------------- Nodos ----------------
    robot_state_publisher = Node(
        name='simple_diff_robot_state_publisher',
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description,
                     'use_sim_time': use_sim_time}]
    )

    rviz_node = Node(
        name='rviz2',
        package='rviz2',
        executable='rviz2',
        arguments=['-d', rviz_config_path, '-f', fixed_frame],
        parameters=[{'use_sim_time': use_sim_time}],
        condition=IfCondition(use_rviz)
    )

    gz_sim_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(gz_launch_path, 'gz_sim.launch.py')),
        launch_arguments={
            'gz_args': [world, ' -r -v 4'],
            'on_exit_shutdown': 'true',
        }.items()
    )

    gz_model_create = Node(
        name='gz_model_create',
        package='ros_gz_sim',
        executable='create',
        output='screen',
        arguments=['-topic', '/robot_description',
                   '-name', 'simple_diff_robot',
                   '-z', '0.02']
    )

    gz_bridge = Node(
        name='gz_bridge',
        package='ros_gz_bridge',
        executable='parameter_bridge',
        output='screen',
        parameters=[{'config_file': bridge_config_path,
                     'use_sim_time': use_sim_time}],
    )

    return LaunchDescription([
        world_arg,
        use_sim_time_arg,
        use_rviz_arg,
        fixed_frame_arg,
        robot_state_publisher,
        rviz_node,
        gz_sim_launch,
        gz_model_create,
        gz_bridge,
    ])
