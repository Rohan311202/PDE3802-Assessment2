# PDE3802 Assessment 2 — Real-Time 3D Object Detection & 6-DoF Pose Estimation

## 1. Project Overview
This repository contains the complete perception, 6-DoF pose estimation, and ROS 2 visualisation system for **PDE3802 (AI in Robotics) Assessment 2**. Running on a **Raspberry Pi 5** with a **PiCamera**, the pipeline detects and estimates the real-time 3D position and orientation of **five rigid everyday objects** simultaneously:

1. **Two Planar ArUco Objects** (`tissue_box`, `phone`) tracked via `DICT_5X5_100` markers using OpenCV `SOLVEPNP_IPPE_SQUARE`.
2. **Three Markerless Objects** (`ac_remote`, `tape_dispenser`, `tv_remote`) tracked via a custom-trained **YOLO11n-pose** (`NCNN`) 6-keypoint detection model paired with `SOLVEPNP_SQPNP` and Levenberg-Marquardt refinement (`solvePnPRefineLM`).

Each detected object is broadcast in real time as an independent dynamic child TF frame relative to `camera_optical_frame` on `/tf` and visualised live in **RViz2** alongside the annotated camera feed (`/object_pose/image`).

---

## 2. System Architecture & Data Flow

```text
PiCamera (640x480 @ 15 FPS, V4L2)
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
├── aruco/                  # ArUco marker generation, printing assets, and detection tests
├── calibration/            # Camera intrinsic calibration script, README, and calib.npz
├── camera/                 # PiCamera V4L2 capture utilities and resolution checks
├── config/                 # Runtime configuration (objects.yaml) for markers, keypoints, and thresholds
├── datasets/               # Dataset metadata, Roboflow export notes, and split summaries
├── documentation/          # 3D keypoint CAD/measurement specs and weekly lab workbooks
│   ├── week10/             # Completed Week 10 Raspberry Pi and ROS lab workbook
│   └── week11/             # Completed Week 11 Lab 1 & Lab 2 documentation
├── markerless/             # YOLO11n-pose training notebooks, NCNN export, and offline PnP checks
├── models/                 # Exported YOLO11n-pose NCNN weights (best_ncnn_model)
├── results/                # Calibration plots, validation batches, and PnP reprojection outputs
├── ros_integration/        # ROS 2 Jazzy workspace package (pde3802_pose) & launch files
├── scripts/                # Helper automation and verification scripts
├── tests/                  # Unit and integration test logs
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

### Stage 2: Dataset & Markerless Pose Model (`datasets/`, `markerless/`, `models/`)
* **Dataset:** 214 raw images captured across varied viewpoints, distances, and lighting, annotated with 6 ordered keypoints (`k0`–`k5`) per object in Roboflow and augmented to **518 images** (`v1`).
* **Training:** `yolo11n-pose` trained for **80 epochs** at `imgsz=416` (`batch=16`).
* **Validation Metrics:** **Box mAP50 = `0.999`**, **Pose mAP50 = `0.894`**.
* **Edge Deployment Export:** Exported to **NCNN (`best_ncnn_model`, `imgsz=416`)** for fast CPU inference on Raspberry Pi 5.
* **Offline `solvePnP` Check:** Verified on unseen test images (`z = 1.058 m` at ~1.0 m ruler distance, `9.3 px` reprojection error on `ac_remote`).

### Stage 3: ROS 2 Jazzy & RViz2 Integration (`ros_integration/`, `config/`)
* **Docker Environment:** Containerised ROS 2 Jazzy vision stack (`pde3802/ros:jazzy-vision`) with OpenCV 4.11, NumPy 1.26.x, Ultralytics, `tf2_ros`, and `rviz2`.
* **TF Tree:** Static transform `camera_link → camera_optical_frame` (`+x` right, `+y` down, `+z` forward) + dynamic child frames broadcast at runtime on `/tf` with exponential moving average smoothing (`smoothing_alpha: 0.6`).
* **Single-Command Launch:** `pose_demo.launch.py` launches the static transform publisher, `object_pose_node`, and `rviz2` with the saved layout (`pose_demo.rviz`).

---

## 6. How to Build & Run (Raspberry Pi)

```bash
# 1. Allow local GUI forwarding and start the ROS 2 Docker container
xhost +local:
cd ~/pde3802_docker
docker compose up -d
docker compose exec ros bash

# 2. Build and source the pde3802_pose ROS 2 package
cd /root/ros2_ws
colcon build --symlink-install --packages-select pde3802_pose
source install/setup.bash

# 3. Launch the full 5-object pose estimation & RViz2 demo
ros2 launch pde3802_pose pose_demo.launch.py
```

---

## 7. Experimental Results & Evaluation *(To Be Completed After Live Demo)*

### 7.1 Live Distance Accuracy (`tf2_echo` vs. Ruler)
| Object | Method | True Distance (m) | Measured `z` (m) | Absolute Error (m) | Reprojection Error (px) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `tissue_box` | ArUco ID 0 | 0.400 | | | |
| `phone` | ArUco ID 1 | 0.400 | | | |
| `ac_remote` | YOLO11n-pose | 1.000 | 1.058 *(offline)* | 0.058 | 9.3 |
| `tape_dispenser` | YOLO11n-pose | | | | |
| `tv_remote` | YOLO11n-pose | | | | |

### 7.2 Runtime Performance & Observations
* **Live Frame Rate (`/tf` Hz):** 
* **Key Observations & Limitations:** 

---

## 8. Team Contributions

### Member 1 — Hardware, Camera Calibration & ArUco Pipeline (Raspberry Pi)
* Configured the Raspberry Pi 5, PiCamera (`640×480` V4L2 capture), and `pde3802/ros:jazzy-vision` Docker environment.
* Performed camera intrinsic calibration (`9×6` chessboard) and verified `calibration/calib.npz` (`RMS = 0.595 px`).
* Printed, measured (`0.050 m`), and validated `DICT_5X5_100` ArUco markers (`tissue_box`, `phone`) on hardware.
* Executed live ROS 2 TF2 node verification (`tf2_echo`, `view_frames`), physical ruler accuracy tests, and RViz2 live testing.

### Member 2 — Markerless AI Pipeline, 3D Keypoints & Pose Validation
* Measured physical dimensions and defined 3D keypoint coordinate frames (`k0`–`k5` in metres) for `ac_remote`, `tape_dispenser`, and `tv_remote`.
* Curated and annotated the 6-keypoint dataset (`214` raw / `518` augmented images) in Roboflow.(Labelling)
* Trained the `yolo11n-pose` model (`Box mAP50 = 0.999`, `Pose mAP50 = 0.894`), exported `best_ncnn_model` (`imgsz=416`), and validated offline 6-DoF `solvePnP` accuracy (`kp_pnp_check.py`).(Through google colab)
* Authored `config/objects.yaml`, 3D keypoint CAD/reference documentation, and weekly lab reports.

### Shared Responsibilities
* ROS 2 package integration (`pde3802_pose`), multi-object TF2 broadcasting (`circle_tf_node`, `object_pose_node`), and `pose_demo.launch.py` integration.
* End-to-end 5-object system benchmarking, troubleshooting, final presentation, and live demonstration.

---

## 9. Project Status
* **Week 10 Lab (Completed):** Raspberry Pi 5 OS setup, Docker environment configuration, and ROS 2 fundamentals (`documentation/week10/`).
* **Week 11 Lab 1 (Completed):** Camera calibration (`calib.npz`), 5-object selection, 3D keypoint coordinate definitions (`objects.yaml`), Roboflow dataset creation, YOLO11n-pose NCNN training, and offline `solvePnP` verification.
* **Week 11 Lab 2 (Completed / In Verification):** ROS 2 TF2 static & dynamic broadcasters, live ArUco tracking in RViz2, single-command `pose_demo.launch.py` setup, and NCNN keypoint model deployment.
* **Final Demo & Report (Upcoming):** Complete 5-object live accuracy table (Section 7.1), record final FPS and runtime observations (Section 7.2), and finalise demonstration slides.

---

## 10. Notes & Operational Guidelines
* **Units & Coordinate Convention:** All 3D coordinates and `marker_length_m` values in `config/objects.yaml` must be expressed in **metres** (not centimetres), and camera capture resolution must remain `640 × 480` to match `calib.npz`. In `camera_optical_frame`, `+X` points right, `+Y` points down, and `+Z` points forward out of the lens.
* **Exclusive Camera Access:** Only one process can open `/dev/video0` at a time. Always stop `object_pose_node` (`Ctrl+C`) before running standalone scripts such as `capture_images.py`, and vice versa.
* **RViz2 Display Forwarding:** Run `xhost +local:` on the Raspberry Pi desktop session after every reboot so the Docker container can open RViz2 on `DISPLAY=:0`. Set `Frame Timeout` to `2.0 s` in RViz2 so occluded or out-of-view objects clear cleanly rather than leaving stale transforms.
* **Runtime Parameter Tuning:** Detection confidence (`conf`), keypoint threshold (`kpt_conf`), reprojection cutoff (`max_reproj_px`), and EMA smoothing (`smoothing_alpha`) can all be adjusted directly in `config/objects.yaml` without rebuilding the ROS 2 package.
