import os

from ament_index_python.packages import (
    get_package_share_directory
)

from launch import LaunchDescription
from launch.actions import (
    ExecuteProcess,
    SetEnvironmentVariable
)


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

    return LaunchDescription([
        gazebo_resources,
        gazebo_partition,
        gazebo
    ])