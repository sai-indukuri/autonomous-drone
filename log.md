## Nov 5, 2026
- Installed WSL2, Ubuntu 22.04, ROS 2 Humble, Gazebo Classic 11
- Fixed .bashrc to load /opt/ros/humble
- Set up Git + GitHub SSH

## Nov 5, 2026 (Linux session 1)
- Practiced navigation: pwd, ls -la, cd, cd -, cd ..
- Files: mkdir -p, touch, cp, mv, rm, rm -r, echo >
- Completed folder challenge

## Dec 24, 2026 (Drone bench setup)
- Flashed ArduCopter 4.7.3 on Pixhawk 2.4.8, bound FrSky R-XSR to Taranis Q X7
- Calibrated radio, accelerometer, compass and ESCs, fixed motor order and direction
- Set up flight modes, kill switch, battery monitor, tested radio failsafe
- Debugged: no RC input was caused by the receiver plug being upside down

## Dec 25, 2026 (ROS 2 basics)
- Learned nodes, topics, packages, workspaces and colcon build using turtlesim
- Wrote first Python publisher and subscriber (py_pubsub)
- Learned how to read "Package not found" vs "No executable found"

## Dec 26, 2026 (person_follower)
- Built person_follower: a simulated person publishes a position, follower turns left, right or holds
- Wrote a launch file to start both nodes
- Made the person walk back and forth instead of random positions
- Debugged: build failed because setup.py used ":" instead of "=" in console_scripts
