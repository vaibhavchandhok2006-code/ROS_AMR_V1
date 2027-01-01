# ROS 2 Differential-Drive Robot (Simulation)

A small simulation project: a differential-drive robot that maps a Gazebo
world and navigates in it.

## Features
- Differential-drive robot model (URDF) with a LiDAR
- Custom Gazebo world with walls and obstacles
- Keyboard teleoperation
- Mapping with SLAM Toolbox and navigation with Nav2

## About this repository
I built this project myself while following the resources below. Nav2 and
SLAM Toolbox are used as standard packages. The work was done locally, so
this repository is a snapshot of the finished package, not its
development history.

## Learning resources
- Kevin Wood Robotics (YouTube)
- Articulated Robotics series (Josh Newans)
- AI-generated study guides used alongside these tutorials

## Build and run (ROS 2 Humble)
Put this package in the `src` folder of a ROS 2 workspace, then:

    cd ~/your_ws
    colcon build --symlink-install --packages-select wheeled_robot
    source install/setup.bash
    ros2 launch wheeled_robot gazebo.launch.py

In separate terminals (source the workspace in each):

    ros2 run teleop_twist_keyboard teleop_twist_keyboard
    ros2 launch slam_toolbox online_async_launch.py use_sim_time:=true
    ros2 launch nav2_bringup navigation_launch.py use_sim_time:=true

## Next steps
- Fuse IMU and wheel odometry with an EKF
