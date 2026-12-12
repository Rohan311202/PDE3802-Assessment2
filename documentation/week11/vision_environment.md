# Week 11 Lab 1 - Vision Environment Preparation

## Project Information

- Module: PDE3802 Artificial Intelligence in Robotics
- Assessment: Assessment 2
- Group: 11
- Contributor: Member 1 - Group Leader
- Documentation date: 12 December 2026

## Completed Environment Preparation

- Configured access to the Raspberry Pi.
- Verified USB camera connectivity.
- Built the pde3802/ros:jazzy-vision Docker image.
- Transferred the lecturer-provided Week 11 starter archive.
- Extracted the starter files into ~/week11.
- Installed OpenCV on the Raspberry Pi host.
- Verified camera-supported resolutions.
- Used 640 x 480 resolution for image acquisition.

## Environment Verification

| Component | Result |
| --- | --- |
| Raspberry Pi access | PASS |
| USB camera connectivity | PASS |
| Docker vision image build | PASS |
| Starter files extraction | PASS |
| Host OpenCV installation | PASS |
| Camera image acquisition | PASS |

## Camera Configuration

- Camera device: /dev/video0
- Resolution: 640 x 480
- Supported maximum frame rate at this resolution: 30 FPS
- Camera pixel format: YUYV

## Calibration

Camera calibration was subsequently completed using
a 9 x 6 inner-corner chessboard with a measured
square size of 0.019 metres.

The final calibration accepted 21 of 25 images
and achieved an RMS reprojection error of 0.595 pixels.

Calibration results are documented separately in
the calibration directory.

## Remaining Verification

The ROS 2 vision container runtime, RViz, TF broadcasting
and live pose estimation will be verified during Week 11 Lab 2.

Camera focus and physical pose accuracy require further
verification during system integration.
