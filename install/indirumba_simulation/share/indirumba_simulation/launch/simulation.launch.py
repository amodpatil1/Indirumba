import os

from ament_index_python.packages import (
    get_package_share_directory
)

from launch import LaunchDescription
from launch.actions import (
    ExecuteProcess,
    SetEnvironmentVariable,
    DeclareLaunchArgument
)

from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration

def generate_launch_description():

    # Locate the installed simulation package
    package_dir = get_package_share_directory(
        'indirumba_simulation'
    )

    # Define model directory
    models_dir = os.path.join(
        package_dir,
        'models'
    )

    # Define warehouse world with Indirumba
    world_file = os.path.join(
        package_dir,
        'worlds',
        'warehouse_indirumba.sdf'
    )

    # Preserve existing Gazebo resource paths
    existing_path = os.environ.get(
        'IGN_GAZEBO_RESOURCE_PATH',
        ''
    )

    resource_path = os.pathsep.join(
        filter(None, [models_dir, existing_path])
    )

    # Configure Gazebo resource path
    gazebo_resources = SetEnvironmentVariable(
        name='IGN_GAZEBO_RESOURCE_PATH',
        value=resource_path
    )

    # Isolate Gazebo communication
    gazebo_partition = SetEnvironmentVariable(
        name='IGN_PARTITION',
        value='indirumba_debug'
    )
    
    teleop_argument = DeclareLaunchArgument(
        'teleop',
        default_value='true',
        description='Enable keyboard teleoperation'
    )

    # Start Gazebo
    gazebo = ExecuteProcess(
        cmd=[
            'ign',
            'gazebo',
            '-v',
            '4',
            world_file
        ],
        output='screen'
    )
    
    bridge = ExecuteProcess(
        cmd=['ros2',
             'run',
             'ros_gz_bridge',
             'parameter_bridge',
             
             '/model/indirumba/cmd_vel'
            '@geometry_msgs/msg/Twist'
            ']ignition.msgs.Twist',

            '/model/indirumba/odometry'
            '@nav_msgs/msg/Odometry'
            '[ignition.msgs.Odometry',

            '--ros-args',

            '-r',
            '/model/indirumba/cmd_vel:=/cmd_vel',

            '-r',
            '/model/indirumba/odometry:=/wheel/odometry'
        ],
        output='screen'
    )
    
    teleop = ExecuteProcess(
        cmd=[
            'xterm',
            '-T',
            'Indirumba Teleoperation',
            '-e',
            
            'ros2',
            'run',
            'teleop_twist_keyboard',
            'teleop_twist_keyboard',
            '--ros-args',

            '-p',
            'speed:=0.2',

            '-p',
            'turn:=0.3'
        ],
        condition=IfCondition(
            LaunchConfiguration('teleop')
        ),
        output='screen'
    )


    return LaunchDescription([
        teleop_argument,
        gazebo_resources,
        gazebo_partition,
        gazebo,
        bridge,
        teleop
    ])