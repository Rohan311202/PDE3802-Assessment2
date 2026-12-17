# PDE3802 Assessment 2 — Real-Time 3D Object Detection & 6-DoF Pose Estimation

## 1. Project Overview
This repository documents the developed perception, 6-DoF pose estimation, and ROS 2 visualisation system for **PDE3802 (AI in Robotics) Assessment 2**. Running on a **Raspberry Pi 5** with a **PiCamera**, the pipeline detects and estimates the real-time 3D position and orientation of **five target everyday objects**:

1. **Two Planar ArUco Objects** (`tissue_box`, `phone`) tracked via `DICT_5X5_100` markers using OpenCV `SOLVEPNP_IPPE_SQUARE`.
2. **Three Markerless Objects** (`ac_remote`, `tape_dispenser`, `tv_remote`) tracked via a custom-trained **YOLO11n-pose** (`NCNN`) 6-keypoint detection model paired with `SOLVEPNP_SQPNP` and Levenberg-Marquardt refinement (`solvePnPRefineLM`).

Each detected object is broadcast in real time as an independent dynamic child TF frame relative to `camera_optical_frame` on `/tf` and visualised live in **RViz2** alongside the annotated camera feed (`/object_pose/image`).

---

## 2. System Architecture & Data Flow

```text
PiCamera (640x480, V4L2, configured 15 FPS)
       │
       ▼
┌──────────────────────────────────────────────────────────┐
│                 object_pose_node (ROS 2)                 │
│                                                          │
│  ├──► ArUco Pipeline (DICT_5X5_100, 0.050 m)             │
│  │      └──► cv2.solvePnP (IPPE_SQUARE)                  │
│  │                                                       │
│  └──► Keypoint Pipeline (YOLO11n-pose NCNN, imgsz=416)   │
│         └──► cv2.solvePnP (SQPNP + RefineLM)             │
│                                                          │
│  └──► Exponential Moving Average Smoothing (alpha = 0.6) │
└─────────────────────────┬────────────────────────────────┘
                          │
           ┌──────────────┴──────────────┐
           ▼                             ▼
   /tf (TransformStamped)       /object_pose/image
   camera_link                  (Live RGB Axes &
     └── camera_optical_frame    Keypoint Overlay)
           ├── tissue_box
           ├── phone
           ├── ac_remote
           ├── tape_dispenser
           └── tv_remote
           │                             │
           └──────────────┬──────────────┘
                          ▼
               RViz2 Live Visualisation
```

---

## 3. Repository Structure

```text
PDE3802-Assessment2/
├── calibration/            # Camera intrinsic calibration script, README, and calib.npz
├── camera/                 # Camera image capture utility
├── config/                 # Runtime configuration (objects.yaml) for markers, keypoints, and thresholds
├── documentation/          # 3D keypoint CAD/measurement specs and weekly lab workbooks
│   ├── week10/             # Completed Week 10 Raspberry Pi and ROS lab workbook
│   └── week11/             # Week 11 Lab 1 & Lab 2 documentation
├── markerless/             # Offline keypoint-based PnP verification utility
├── results/                # Laboratory evidence and offline PnP results
├── ros_integration/        # ROS 2 Jazzy workspace package (pde3802_pose) & launch files
└── README.md               # Project documentation
```

---

## 4. Target Objects & 3D Specifications

All physical dimensions and 3D keypoint coordinates (`k0`–`k5`) are defined in metres relative to each object's local origin (`k0 = [0.000, 0.000, 0.000]`):

| Object | Detection Method | TF Frame Name | Physical Dimensions (cm) | Pose Solver |
| :--- | :--- | :--- | :--- | :--- |
| **Tissue Box** | ArUco (`DICT_5X5_100`, ID `0`) | `tissue_box` | `21.5 × 10.8 × 6.6` (`0.050 m` marker) | `SOLVEPNP_IPPE_SQUARE` |
| **Phone** | ArUco (`DICT_5X5_100`, ID `1`) | `phone` | `15.0 × 6.7 × 1.0` (`0.050 m` marker) | `SOLVEPNP_IPPE_SQUARE` |
| **AC Remote Control** | YOLO11n-pose (6 keypoints) | `ac_remote` | `14.2 × 5.3 × 1.2` | `SOLVEPNP_SQPNP` + Refine |
| **Tape Dispenser** | YOLO11n-pose (6 keypoints) | `tape_dispenser` | `17.0 × 6.8 (front) / 8.1 (back) × 11.5` | `SOLVEPNP_SQPNP` + Refine |
| **TV Remote Control** | YOLO11n-pose (6 keypoints) | `tv_remote` | `19.8 × 5.0 × 0.8 (front) / 2.2 (back)` | `SOLVEPNP_SQPNP` + Refine |

---

## 5. Technical Implementation Pipeline

### Stage 1: Camera Intrinsic Calibration (`calibration/`)
* **Setup:** `640 × 480` resolution, `9 × 6` internal chessboard corners, `0.019 m` square size.
* **Dataset:** 25 images captured on PiCamera; 21 accepted (84% acceptance rate).
* **Intrinsics (`calib.npz`):** `fx = 1728.079`, `fy = 1727.079`, `cx = 203.601`, `cy = 220.024`.
* **Accuracy:** **RMS reprojection error = `0.595 px`** (well below the `1.0 px` acceptance threshold).

### Stage 2: Dataset & Markerless Pose Model (`markerless/`, `ros_integration/pde3802_pose/models/`)
* **Dataset:** 214 raw images captured across varied viewpoints, distances, and lighting, annotated with 6 ordered keypoints (`k0`–`k5`) per object in Roboflow and augmented to **518 images** (`v1`).
* **Training:** `yolo11n-pose` trained for **80 epochs** at `imgsz=416` (`batch=16`).
* **Validation Metrics:** **Box mAP50 = `0.999`**, **Pose mAP50 = `0.894`**.
* **Edge Deployment Export:** Exported to **NCNN (`best_ncnn_model`, `imgsz=416`)** for fast CPU inference on Raspberry Pi 5.
* **Offline `solvePnP` Check:** Verified on unseen test images (`z = 1.058 m` at an approximate reference distance of 1.0 m, `9.3 px` reprojection error on `ac_remote`).

### Stage 3: ROS 2 Jazzy & RViz2 Integration (`ros_integration/`, `config/`)
* **Docker Environment:** Containerised ROS 2 Jazzy vision stack (`pde3802/ros:jazzy-vision`) with OpenCV 4.11, NumPy 1.26.x, Ultralytics, `tf2_ros`, and `rviz2`.
* **TF Tree:** Static transform `camera_link → camera_optical_frame` (`+x` right, `+y` down, `+z` forward) + dynamic child frames broadcast at runtime on `/tf` with exponential moving average smoothing (`smoothing_alpha: 0.6`).
* **Single-Command Launch:** `pose_demo.launch.py` launches the static transform publisher, `object_pose_node`, and `rviz2` with the saved layout (`pose_demo.rviz`).

---

## 6. Installation, Build and Execution (Raspberry Pi)

### Trained model availability

The trained NCNN model used during development and assessment is retained separately and is not distributed in this public repository. Full markerless detection requires the trained model to be placed in the ROS 2 package at the configured model path. The source code, calibration, configuration and historical evaluation evidence are provided here. Model access for assessment is subject to applicable licensing requirements.

### 6.1 Prerequisites

- Raspberry Pi 5 with a compatible camera.
- Docker and Docker Compose.
- ROS 2 Jazzy vision image: pde3802/ros:jazzy-vision.
- OpenCV, NumPy, Ultralytics and NCNN support.
- RViz2, tf2_ros and tf2_tools.
- Existing PDE3802 Docker Compose configuration.
- Camera access through /dev/video0.

### 6.2 Deploy the ROS 2 package

Run the following on the Raspberry Pi host, not Windows:

```bash
cd ~
git clone https://github.com/Rohan311202/PDE3802-Assessment2.git
mkdir -p ~/ros2_ws/src
cp -r ~/PDE3802-Assessment2/ros_integration/pde3802_pose ~/ros2_ws/src/
```

Use a fresh workspace or back up an existing package before copying.

Verify the configuration and model files:

```bash
ls ~/ros2_ws/src/pde3802_pose/config/
ls ~/ros2_ws/src/pde3802_pose/models/best_ncnn_model/
```

### 6.3 Start Docker

From the Raspberry Pi desktop terminal:

```bash
cd ~/pde3802_docker
docker compose up -d
xhost +local:
docker compose exec ros bash
```

### 6.4 Build the ROS 2 package

Inside the Docker container:

```bash
cd /root/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install --packages-select pde3802_pose
source install/setup.bash
```

### 6.5 Launch the system

```bash
ros2 launch pde3802_pose pose_demo.launch.py
```

For execution without RViz:

```bash
ros2 launch pde3802_pose pose_demo.launch.py rviz:=false
```

### 6.6 Deployment notes

The camera resolution must remain 640 x 480 to match the saved calibration.

The runtime configuration is located at:

`~/ros2_ws/src/pde3802_pose/config/objects.yaml`

These instructions combine the historical Raspberry Pi workflow with the recovered repository structure.

The recovered package has not undergone additional hardware testing.

The repository deployment instructions require the recovered files to be published and accessible.

### 6.7 Verify the running system

Open another terminal inside the ROS 2 container and source
the workspace:

```bash
cd /root/ros2_ws
source install/setup.bash
ros2 node list
ros2 topic list
ros2 topic hz /object_pose/image
ros2 topic hz /tf
```

To inspect an individual object transform:

```bash
ros2 run tf2_ros tf2_echo camera_optical_frame tissue_box
```

Replace tissue_box with phone, ac_remote, tape_dispenser
or tv_remote when the corresponding object is detected.

### 6.8 Expected outputs

- Camera initialisation at 640 x 480.
- Successful NCNN model loading.
- Annotated camera images on /object_pose/image.
- Dynamic object transforms on /tf when valid poses are available.
- Static camera transform on /tf_static.
- Object coordinate axes and frame names in RViz2.

The available object frames depend on successful detection
and pose estimation.

### 6.9 Troubleshooting

| Problem | Recommended action |
|---|---|
| Camera unavailable | Check /dev/video0 and stop competing camera processes. |
| Model fails to load | Verify the NCNN model directory and configuration path. |
| Calibration fails to load | Verify config/calib.npz exists. |
| RViz cannot open display | Check DISPLAY and X11 authentication. |
| No object TF frame | Check detection confidence, lighting and keypoint visibility. |
| Unstable pose | Check calibration, keypoint ordering and reprojection error. |
| Low processing rate | Check Raspberry Pi temperature and CPU workload. |
| Stale TF frames | Configure the RViz TF display timeout to 2 seconds. |

### 6.10 RViz display authentication workaround

If RViz reports an MIT-MAGIC-COOKIE or Qt xcb authentication
error, the following workaround was used during development.

On the Raspberry Pi desktop host:

```bash
cd ~/pde3802_docker
docker compose up -d
xhost +local:
docker cp "$XAUTHORITY" ros_dev:/root/.Xauthority
docker compose exec ros bash
```

Inside the container:

```bash
export XAUTHORITY=/root/.Xauthority
cd /root/ros2_ws
source install/setup.bash
ros2 launch pde3802_pose pose_demo.launch.py
```

The Xauthority file contains authentication information and
must never be committed to the repository.

This workaround assumes XAUTHORITY is set on the host.
Use local display permissions only when necessary and revoke
temporary access after the session.

---

## 7. Experimental Results and Evaluation

### 7.1 Camera calibration and offline validation

| Metric | Result |
|---|---|
| Calibration images captured | 25 |
| Calibration images accepted | 21 |
| Calibration RMS error | 0.595 px |
| Model Box mAP50 | 0.999 |
| Model Pose mAP50 | 0.894 |
| AC remote offline estimated depth | 1.058 m |
| AC remote offline reprojection error | 9.3 px |

The offline AC remote reference distance was approximately
1 metre. An exact physical distance was not independently
verified, so absolute distance accuracy is not claimed.

Model validation metrics do not represent live 6-DoF pose accuracy.

### 7.2 Development and assessed demonstration

| Object | Method | 15 December development | 16 December demonstration |
|---|---|---|---|
| Tissue box | ArUco | Detected | Detected |
| Phone | ArUco | Detected | Detected |
| AC remote | Markerless | Detected | Unsuccessful |
| Tape dispenser | Markerless | Detected | Detected |
| TV remote | Markerless | Detected | Detected |

These outcomes are based on the hardware-testing team member's
reported observations.

All five objects were detected during development testing.
Four of the five objects were detected during the assessed
demonstration.

The phone and tissue box were observed simultaneously during
development. Simultaneous tracking was not demonstrated during
the assessed presentation.

### 7.3 Runtime performance

| Measurement | Historical result |
|---|---|
| Simulated dynamic TF broadcaster | Approximately 20 Hz |
| Annotated image topic | Approximately 3.35 Hz |
| Aggregate object TF topic | Approximately 1.72 Hz |

These measurements were obtained during separate development
tests. They do not represent guaranteed camera frame rates
or individual object tracking rates.

### 7.4 Limitations

- Occasional false-positive markerless detections.
- AC remote detection failure during the assessed demonstration.
- Sensitivity to lighting and object orientation.
- Raspberry Pi thermal limitations.
- Precise translation and rotation accuracy not fully quantified.
- No fresh hardware testing after repository recovery.

Further details are available in
[Testing and Evaluation](documentation/testing_and_evaluation.md).

Historical screenshots and measurement photographs are available
in the [Evidence Directory](results/evidence/README.md).

---

## 8. Team Contributions - Group 11

### Member 1 - Nishant Haulkhory (M01004090)

Role: Group leader, hardware integration and ROS2 deployment.

- Established and maintained the group GitHub repository.
- Configured the Raspberry Pi, camera and Docker environment.
- Performed camera intrinsic calibration using 25 images.
- Captured training datasets and unseen validation images.
- Measured the AC remote and supported object specification checks.
- Configured and tested ArUco markers.
- Implemented and tested static and dynamic TF broadcasting.
- Deployed the trained NCNN model on the Raspberry Pi.
- Integrated and tested object pose estimation in ROS2 and RViz2.
- Investigated runtime errors and implemented defensive pose estimation handling.
- Resolved Docker display authentication issues.
- Conducted hardware development testing and live demonstration.
- Recovered ROS2 package files and organised submission evidence.

### Member 2 - Ivan Pavlovskii (M00957512)

Role: Markerless AI pipeline, keypoint modelling and offline validation.

- Measured physical object dimensions.
- Defined object-specific 3D keypoint coordinates.
- Curated and annotated the dataset using Roboflow.
- Trained the YOLO11n-pose model using Google Colab.
- Exported the trained model to NCNN format.
- Performed offline solvePnP validation on unseen images.
- Prepared object configuration and keypoint documentation.
- Contributed laboratory documentation and experimental results.
- Prepared presentation materials and technical explanations.

### Shared responsibilities

- Project planning and technical coordination.
- Integration of ArUco and markerless detection pipelines.
- Troubleshooting and evaluation.
- Preparation and delivery of the assessed presentation.
- Final project documentation.

### Attribution

The lecturer-provided Week 11 starter package formed the basis
of the ROS2 implementation.

The group adapted, configured, deployed and tested the supplied
components for the five selected target objects.

The exported trained model was supplied by Member 2.
The reconstructed ROS2 components and post-demonstration recovery
work were completed during final repository preparation.

---

## 9. Project Status

| Milestone | Status |
|---|---|
| Raspberry Pi and Docker environment | Completed |
| Camera intrinsic calibration | Completed |
| Object measurements and keypoint definitions | Completed |
| Dataset capture and annotation | Completed |
| YOLO11n-pose training and NCNN export | Completed |
| Static and dynamic TF broadcasting | Completed |
| ArUco and markerless integration | Tested during development |
| RViz2 launch integration | Tested during development |
| Assessed presentation | Completed on 16 December 2026 |
| Repository recovery | Completed locally |
| Controlled physical pose accuracy evaluation | Partially completed |

During development, all five target objects were detected.
During the assessed demonstration, four objects were detected
successfully, while AC remote detection was unsuccessful.

The recovered ROS2 package includes reconstructed components
and has not undergone additional Raspberry Pi testing.

### Supporting documentation

- [Testing and evaluation](documentation/testing_and_evaluation.md)
- [Photographic and screenshot evidence](results/evidence/README.md)
- [Camera calibration](calibration/README.md)
- [Runtime configuration](config/objects.yaml)
- [ROS2 integration](ros_integration/pde3802_pose/)

---

## 10. Notes & Operational Guidelines
* **Units & Coordinate Convention:** All 3D coordinates and `marker_length_m` values in `config/objects.yaml` must be expressed in **metres** (not centimetres), and camera capture resolution must remain `640 × 480` to match `calib.npz`. In `camera_optical_frame`, `+X` points right, `+Y` points down, and `+Z` points forward out of the lens.
* **Exclusive Camera Access:** Only one process can open `/dev/video0` at a time. Always stop `object_pose_node` (`Ctrl+C`) before running standalone scripts such as `capture_images.py`, and vice versa.
* **RViz2 Display Forwarding:** Run `xhost +local:` on the Raspberry Pi desktop session after every reboot so the Docker container can open RViz2 on `DISPLAY=:0`. Set `Frame Timeout` to `2.0 s` in RViz2 so occluded or out-of-view objects clear cleanly rather than leaving stale transforms.
* **Runtime Parameter Tuning:** Detection confidence (`conf`), keypoint threshold (`kpt_conf`), reprojection cutoff (`max_reproj_px`), and EMA smoothing (`smoothing_alpha`) can all be adjusted in the deployed package configuration at `~/ros2_ws/src/pde3802_pose/config/objects.yaml`. Restart the node after making changes.
