# autonomous-drone
 
A quadcopter I'm building from scratch that will fly on its own and follow a person using computer vision and ROS 2.
 
**Status:** the hardware is built and bench tested, waypoint missions fly in simulation, and the follow logic runs in ROS 2 with a simulated person. First real flight is next.
 
## Roadmap
 
- [x] **Bench setup:** calibration, motor checks and failsafe tests
- [x] **Simulation:** fly a waypoint mission and return home
- [x] **Follow logic:** ROS 2 nodes and launch file with a simulated person
- [ ] **Level 1:** stable manual flight
- [ ] **Level 2:** GPS waypoint missions and return to home on the real drone
- [ ] Control the simulated drone from ROS 2 with MAVROS
- [ ] Replace the simulated person with real detection (OpenCV and YOLO)
- [ ] **Level 3:** the real drone follows a person
 
## Repository
 
| Path | What's in it |
|---|---|
| [`person_follower`](person_follower) | ROS 2 package that decides which way to turn to keep a person centered |
| [`missions`](missions) | Waypoint missions for Mission Planner |
| [`log.md`](log.md) | What I worked on each session, and the bugs I fixed |
 
## Hardware
 
| Part | Used |
|---|---|
| Flight controller | Pixhawk 2.4.8 running ArduCopter 4.7.3 |
| GPS | u-blox NEO-M9N with compass |
| Motors | 4x A2212/13T 1000KV |
| ESCs | 4x 30A |
| Propellers | 1045 |
| Radio | FrSky Taranis Q X7 with R-XSR receiver |
| Battery | 3S LiPo |
 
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
 
The hold zone in the middle keeps the drone from constantly twitching left and right.
 
### Run it
 
Needs Ubuntu 22.04 and ROS 2 Humble.
 
```bash
mkdir -p ~/learn_ws/src && cd ~/learn_ws/src
git clone https://github.com/sai-indukuri/autonomous-drone.git
cd ~/learn_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install --packages-select person_follower
source install/setup.bash
ros2 launch person_follower follow.launch.py
```
 
## Missions
 
[`first_mission_sim.waypoints`](missions/first_mission_sim.waypoints) takes off to 10 m, flies three waypoints at 15 m, then returns home and lands. It is set at the simulator's default location in Australia.
 
To fly it in simulation:
 
1. In Mission Planner, open **Simulation** and choose **Multirotor**
2. On the **Plan** screen, click **Load File**, pick the mission, then click **Write**
3. On the **Data** screen, set the mode to **Guided**, arm, and take off to 10 m
4. Switch to **Auto**
 