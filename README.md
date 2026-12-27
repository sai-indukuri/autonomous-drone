# robotics-learning-log
 
My notes and practice code as I learn robotics, working toward an autonomous drone that can follow a person.
 
- [`log.md`](log.md): what I worked on each session
- [`person_follower`](person_follower): ROS 2 package that decides which way to turn to keep a person centered
 
## person_follower
 
A first version of the drone's follow logic, using a simulated person instead of a camera.
 
```
person  -->  /person_position  -->  follower
             (Float32, 0 to 1)      LEFT / HOLD / RIGHT
```
 
| Node | What it does |
|---|---|
| `person` | Publishes a simulated person walking back and forth, 10 times a second |
| `follower` | Reads the position and decides which way to turn |
 
The position is where the person is across the image: 0 is the left edge, 0.5 is the center, 1 is the right edge.
 
| Position | Decision |
|---|---|
| Below 0.4 | Turn left |
| 0.4 to 0.6 | Hold |
| Above 0.6 | Turn right |
 
### Run it
 
Needs Ubuntu 22.04 and ROS 2 Humble.
 
```bash
mkdir -p ~/learn_ws/src && cd ~/learn_ws/src
git clone https://github.com/sai-indukuri/robotics-learning-log.git
cd ~/learn_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install --packages-select person_follower
source install/setup.bash
ros2 launch person_follower follow.launch.py
```
 
## Next
 
- [x] Publisher, subscriber and launch file
- [ ] Fly a simulated drone with ArduPilot SITL
- [ ] Control it from ROS 2 with MAVROS
- [ ] Replace the simulated person with real detection (OpenCV and YOLO)
- [ ] Simulated drone follows a real person on video
