# Week 11 Lab 1 - Part D: Dataset Capture

## Project Information

- Module: PDE3802 Artificial Intelligence in Robotics
- Assessment: Assessment 2
- Group: 11
- Contributor: Member 1 - Group Leader
- Date: 12 December 2026

## Objective

Capture training images using the Raspberry Pi camera for
markerless object detection and keypoint-based pose estimation.

## Hardware and Software

- Raspberry Pi
- USB camera
- Image resolution: 640 x 480
- Python 3
- OpenCV
- Lecturer-provided capture_images.py script

## Dataset Capture Results

| Dataset | Capture status |
| --- | --- |
| AC remote | Completed |
| TV remote | Completed |
| Tape dispenser | Completed |
| Mixed objects - 50 images | Completed |
| Empty backgrounds - 20 images | Completed |

## Capture Procedure

Images were captured using the lecturer-provided capture script
on the Raspberry Pi.

Multiple capture batches were collected for the three markerless
objects, including handheld and tabletop arrangements.

Object positions, orientations and backgrounds were varied to
provide diversity for model training.

Mixed images included combinations of the AC remote, TV remote
and tape dispenser.

Background images were captured without target objects.

## Quality Control

Captured images were visually inspected during acquisition.
Unsatisfactory batches were recaptured where necessary.

Final image selection, filtering and annotation are assigned
to Member 2.

Final usable image counts remain subject to Member 2's review.

## Individual Responsibilities

### Member 1

- Raspberry Pi and camera operation
- Camera calibration
- Individual object image capture
- Mixed-object image capture
- Empty background image capture
- Dataset preparation for transfer
- Dataset capture documentation

### Member 2 - Ivan

- Final image selection and filtering
- Manual bounding-box annotation
- Manual keypoint annotation
- Roboflow dataset preparation
- Lab 1 Part E: Dataset annotation
- Lab 1 Part F: Model training and export
- Lab 1 Part G: Offline pose verification

## Dataset Storage

Raw image datasets are stored separately from the GitHub
repository to avoid committing large image collections.

## Completion Status

Week 11 Lab 1 Part D: Capture completed.

Final dataset selection, annotation, model training and
offline pose verification remain assigned to Member 2.

The next implementation milestone for Member 1 is
Week 11 Lab 2: ROS 2, TF and RViz integration.

## Dataset Orientation Correction - 12 December 2026

Following feedback from Member 2, the sideways object
images were corrected using OpenCV.

- Applied a 90-degree clockwise rotation.
- Preserved the original image datasets.
- Separated AC remote and TV remote image batches.
- Visually inspected the corrected images.
- Prepared four corrected ZIP archives.
- Transferred the corrected datasets to Member 2.

### Corrected Dataset Inventory

| Dataset | Expected raw image count |
| --- | ---: |
| AC remote | 160 |
| TV remote | 240 |
| Tape dispenser | 77 |
| Mixed objects | 50 |
| Total | 527 |

The original calibration and background images remain unchanged.
The corrected images are intended for model training.
Final image selection and manual annotation remain the
responsibility of Member 2.

Existing annotations must be adjusted if reused on rotated images.
Live pose estimation must use calibration parameters matching
the actual camera image orientation and resolution.

