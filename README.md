# autonomous-drone

A quadcopter I'm building from scratch that will follow a person using computer vision and ROS 2.

**Status:** the drone has made its first manual flight. In simulation, my ROS 2 nodes take off, fly a square, and turn the drone toward a person that YOLO finds in a recorded video.

## How it works

```
Video or camera
      |
  detector              YOLO finds the person
      |                 /person_position (Float32, 0 to 1)
  follow_drone          decides how fast to turn
      |                 /mavros/setpoint_velocity/cmd_vel_unstamped (Twist)
  MAVROS                translates between ROS 2 and MAVLink
      |
  ArduPilot             keeps the drone stable and runs the motors
```

My code decides where the drone should go. ArduPilot handles staying in the air, and the radio transmitter can always take over.

The position is where the person is across the image: 0 is the left edge, 0.5 is the center, 1 is the right edge. `follow_drone` is a proportional controller, so the further the person is from the center, the faster the drone turns, up to a safe limit.

## Roadmap

- [x] Bench setup: calibration, motor checks and failsafe tests
- [x] Waypoint mission and return home in simulation
- [x] Control the simulated drone from ROS 2 with MAVROS
- [x] First manual flight
- [x] Turn the simulated drone toward a person detected with YOLO
- [ ] Close the loop with a live camera, so turning re-centers the person
- [ ] Kalman filter to keep tracking when detection drops out
- [ ] **Level 1:** stable hover and position hold
- [ ] **Level 2:** waypoint missions and return to home on the real drone
- [ ] **Level 3:** the real drone follows a person

## Nodes

| Package | Node | What it does |
|---|---|---|
| `person_follower` | `detector` | Finds a person in a video with YOLO and publishes their position |
| `person_follower` | `person` | Stand-in for the detector: a simulated person walking back and forth |
| `person_follower` | `follower` | First version of the logic: prints LEFT, HOLD or RIGHT |
| `drone_control` | `takeoff` | Sets GUIDED mode, arms, and takes off to 10 m |
| `drone_control` | `square` | Flies a 50 m square using position targets |
| `drone_control` | `follow_drone` | Turns the drone toward the person |

## Run it in simulation

Needs Ubuntu 22.04, ROS 2 Humble, [ArduPilot SITL](https://ardupilot.org/dev/docs/building-setup-linux.html) and MAVROS.

### Install

```bash
sudo apt install ros-humble-mavros ros-humble-mavros-extras
sudo /opt/ros/humble/lib/mavros/install_geographiclib_datasets.sh
pip3 install --user ultralytics "numpy<2" "setuptools==59.6.0"

mkdir -p ~/learn_ws/src && cd ~/learn_ws/src
git clone https://github.com/sai-indukuri/autonomous-drone.git
cd ~/learn_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install
```

### Run

Use one terminal for each. In terminals 3 and 4, run `source ~/learn_ws/install/setup.bash` first.

1. Simulator:

   ```bash
   cd ~/ardupilot
   Tools/autotest/sim_vehicle.py -v ArduCopter --console --map --out 127.0.0.1:14551
   ```

2. MAVROS:

   ```bash
   ros2 launch mavros apm.launch fcu_url:=udp://127.0.0.1:14551@ namespace:=mavros
   ```

3. Take off, press Ctrl+C once it is hovering at 10 m, then start following:

   ```bash
   ros2 run drone_control takeoff
   ros2 run drone_control follow_drone
   ```

4. A source of positions, either the simulated person or YOLO:

   ```bash
   ros2 run person_follower person
   ros2 run person_follower detector
   ```

To use `detector`, set `VIDEO` and `MODEL` at the top of `person_detector.py` to your own video and YOLO model file.

## Known limits

- **Open loop:** the detector uses a recorded video, so turning the drone does not re-center the person. If they stand off to one side, the drone keeps turning.
- **Turning only:** the drone does not move forward or back to keep its distance yet.
- **One person:** it follows whoever YOLO is most confident about, and does not track a specific person.

## Hardware

| Part | Used |
|---|---|
| Flight controller | Pixhawk 2.4.8 running ArduCopter 4.7.3 |
| GPS | u-blox NEO-M9N with compass |
| Motors | 4x A2212/13T 1000KV |
| ESCs | 4x 30A |
| Propellers | 1045 |
| Radio | FrSky Taranis Q X7 with R-XSR receiver |
| Battery | 3S 4000 mAh LiPo |

## Also in this repo

- [`log.md`](log.md): what I worked on each session, and the bugs I fixed
- [`missions`](missions): a waypoint mission for Mission Planner, set at the simulator's default location in Australia