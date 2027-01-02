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

## Dec 27, 2026 (ROS 2 controls a simulated drone)
- Set up ArduPilot SITL in Ubuntu and connected it to ROS 2 with MAVROS
- Wrote a takeoff node using services (set mode, arm, takeoff)
- Wrote a square node that publishes position targets and checks distance to each corner
- Debugged: MAVROS topics had no /mavros prefix until namespace:=mavros was set

## Dec 29, 2026 (YOLO turns the simulated drone)
- Wrote follow_drone: proportional controller that turns the drone toward the person
- Wrote person_detector: YOLO finds a person in a video and publishes their position
- Learned why it kept spinning: a recorded video is open loop, so turning never re-centers the person
- Debugged: installing YOLO upgraded setuptools and broke colcon, fixed by pinning 59.6.0

## Dec 30, 2026 (Level 1 complete)
- Flew outside in Stabilize, AltHold and Loiter
- Flight log showed Loiter holding within about 15 cm with hands off the sticks
- Logs also showed two 2-second radio dropouts and high battery voltage sag

## Dec 31, 2026 (Closed the loop)
- Wrote person_sim: the person moves in view as the drone turns
- Drone turned 24 degrees to face the person in about 2.5 seconds without overshooting

## Jan 1, 2027 (Kalman filter)
- Measured the baseline: following someone walking at 8 deg/s lags 8.4 degrees behind, as predicted by theory
- Wrote a Kalman filter that estimates the person's direction and speed
- Wrote follow_kalman: feedback plus feedforward from the estimated speed
- Average error fell from 8.1 to 0.6 degrees in simulation, with the person hidden 25% of the time