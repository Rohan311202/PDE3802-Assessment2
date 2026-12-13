# ROS 2, RViz and Static TF Validation

## Contribution

Member 1 - Raspberry Pi ROS 2 environment verification,
RViz configuration and static transform testing.

## Part A - Docker Environment

- ROS distribution: Jazzy.
- Docker image: pde3802/ros:jazzy-vision.
- Container: ros_dev.
- ROS_DOMAIN_ID: 11.
- OpenCV version: 4.11.0.
- NumPy version: 1.26.4.
- Ultralytics version: 8.4.225.
- Camera devices detected: /dev/video0 and /dev/video1.

Environment verification: PASSED.

## Part B - RViz

RViz was successfully launched inside the Docker container
and displayed on the Raspberry Pi desktop.

The initial X11 authentication problem was resolved using
temporary display authentication configuration.

No authentication credentials are included in this repository.

RViz startup verification: PASSED.

## Part C - ROS 2 Communication

The ROS 2 talker demonstration was executed successfully.

Verified topics:

- /chatter
- /parameter_events
- /rosout

The /chatter topic published std_msgs/msg/String messages.

Measured publishing frequency: approximately 1 Hz.

ROS 2 communication verification: PASSED.

## Part D - Static Transform

Lecturer-provided command:

ros2 run tf2_ros static_transform_publisher --x 0.1 --y 0 --z 0.5 --yaw 0.785 --frame-id camera_optical_frame --child-frame-id test_object

### Transform Parameters

| Parameter | Value |
|---|---|
| Parent frame | camera_optical_frame |
| Child frame | test_object |
| X translation | 0.100 m |
| Y translation | 0.000 m |
| Z translation | 0.500 m |
| Yaw | 0.785 rad |

### Measured Quaternion

| Component | Value |
|---|---:|
| X | 0.000 |
| Y | 0.000 |
| Z | 0.382 |
| W | 0.924 |

### Verification Commands

ros2 run tf2_ros tf2_echo camera_optical_frame test_object

ros2 run tf2_tools view_frames

## RViz Verification

- Fixed frame: camera_optical_frame.
- TF frame names enabled.
- TF axes enabled.
- TF arrows enabled.
- Static object frame displayed successfully.
- TF tree generated and inspected.

## Optical Coordinate Convention

- Positive X: Right.
- Positive Y: Down.
- Positive Z: Forward.

The test object was positioned 10 cm to the right
and 50 cm forward relative to the optical frame.

## Results

| Test | Result |
|---|---|
| Docker environment | PASSED |
| ROS 2 communication | PASSED |
| RViz startup | PASSED |
| Static transform publication | PASSED |
| Transform numerical verification | PASSED |
| TF tree generation | PASSED |

## Limitations

The static transform uses predefined coordinates.
This test validates ROS 2 transform publication and
visualisation rather than physical object pose accuracy.

Temporary X11 authentication may need refreshing
after restarting the desktop session or container.
