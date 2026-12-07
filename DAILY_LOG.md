> 2026-12-05 (Day1)
- 1.Done:Installed ROS 2 Jazzy on Ubuntu 24.04, Verified talker/listener and turtiesim.
- 2.Fixed:Switched ROS 2 apt mirro from nyist(404) to ustc, installed colcon and can-utils.
- 3.Learned:Topic Pub.Sub, ros2 node/topic list/echo, Linux pipe and grep.
- 4.Next:Create my first ROS2 Python publisher & subscriber package.
 
> 2026-12-06 (Day2)
- 1.Done: Created ROS 2 Python package my_chassis_pkg; wrote chassis_pub (timer publisher on /chassis_status) and chassis_sub (subscriber) and ran both successfully.
- 2.Bug fixed: typo rclpy.init(atgs=args) -> TypeError: unexpected keyword argument. Read the traceback, found line 24, fixed it and rebuilt.
- 3.Learned: ROS 2 node skeleton (init / create node / spin / shutdown); entry_points in setup.py registers the ros2 run command; colcon build --symlink-install; add source to ~/.bashrc.
- 4.Next(finished): Topic vs Service vs Action examples, parameters and launch file; then push repo to GitHub ros2-can-learning.