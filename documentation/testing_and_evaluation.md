# System Testing and Evaluation - Group 11

## 1. Development environment

- Raspberry Pi with ROS2 Jazzy running inside Docker.
- OpenCV 4.11.0.
- Camera resolution: 640 x 480 pixels.
- YOLO11n-pose model exported to NCNN.
- ROS2 TF and RViz used for pose visualisation.

## 2. Historical development tests

| Test | Observed result |
|---|---|
| Docker container startup | Successful |
| ROS2 publisher and subscriber | Successful |
| Camera calibration | 21 of 25 images accepted |
| Calibration RMS reprojection error | 0.595 pixels |
| Static TF broadcasting | Successful |
| Static TF visualisation in RViz | Successful |
| Dynamic TF broadcasting | Approximately 20 Hz |
| Multiple simulated TF frames | Successful |
| ROS2 pose package compilation | Successful |
| ArUco detection | Successful during development |
| Markerless model deployment | Successful during development |
| RViz launch integration | Successful during development |

## 3. Development testing on 15 December 2026

All five target objects were detected during development testing,
as reported by the hardware-testing team member.

The phone and tissue box were also observed simultaneously.

The measured image topic publication rate was approximately 3.35 Hz
during one test. The aggregate TF publication rate was approximately
1.72 Hz during another test.

These measurements are topic publication rates, not guaranteed
camera frame rates or individual object tracking rates.

## 4. Assessed demonstration on 16 December 2026

The following outcomes were reported by the group leader:

| Object | Detection method | Reported outcome |
|---|---|---|
| Tissue box | ArUco | Detected |
| Mobile phone | ArUco | Detected |
| TV remote | Markerless | Detected |
| Tape dispenser | Markerless | Detected |
| AC remote | Markerless | Detection unsuccessful |

TF axes were visible in RViz during the demonstration.

Simultaneous multi-object tracking was not demonstrated during
the assessed presentation.

Precise translation and rotation accuracy were not independently
quantified during the demonstration.

## 5. Technical challenges

- Occasional false-positive markerless detections.
- Sensitivity to lighting, viewing angle and object orientation.
- Pose estimation instability for some keypoint predictions.
- OpenCV solvePnP exceptions during development.
- Raspberry Pi thermal limitations.
- RViz display authentication inside Docker.

## 6. Corrective actions

- Added defensive exception handling around pose estimation.
- Tested confidence threshold adjustments during development.
- Used reprojection error filtering.
- Used pose smoothing to reduce visual instability.
- Resolved RViz display authentication during hardware testing.

The presence of every development modification in the assessed
demonstration configuration has not been independently verified.

## 7. Configuration and recovery limitations

The repository configuration preserves the group configuration
reported as used during the assessed demonstration.

The ROS2 package was recovered after the demonstration using
the supplied starter files, saved calibration and exported model.

The dynamic TF example and RViz configuration were reconstructed.

Local syntax and configuration checks do not establish successful
execution on Raspberry Pi hardware.

No additional hardware testing was performed after recovery.

## 8. Future improvements

- Improve dataset diversity and keypoint annotation consistency.
- Reduce false-positive detections.
- Improve Raspberry Pi cooling.
- Perform controlled translation and rotation accuracy tests.
- Measure tracking performance for individual objects.
- Evaluate simultaneous tracking under different backgrounds.

## 9. Supporting evidence

See ../results/evidence/README.md for historical screenshots
and physical measurement photographs.
