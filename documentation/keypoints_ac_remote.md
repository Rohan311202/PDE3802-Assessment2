# 3D Keypoint Model: `ac_remote`

- **Object:** AC Remote Control
- **TF Frame Name:** `ac_remote`
- **Detection Method:** Keypoints (`solvePnP`)
- **Overall Dimensions (cm):** Length: `14.2` | Width: `5.3` | Height: `1.2`
- **Coordinate Frame Origin (`k0`):** Key panel, logo end, upper corner (`+X` across width, `+Y` along length toward LCD, `z = 0.000` planar front face).

| Keypoint | Description (Labeller Target) | x (m) | y (m) | z (m) |
| :--- | :--- | :---: | :---: | :---: |
| `k0` | Key panel, logo end, upper corner (origin). | 0.000 | 0.000 | 0.000 |
| `k1` | Key panel, logo end, opposite corner. | 0.045 | 0.000 | 0.000 |
| `k2` | LCD frame, far end, lower corner. | 0.036 | 0.100 | 0.000 |
| `k3` | LCD frame, far end, upper corner. | 0.009 | 0.100 | 0.000 |
| `k4` | Centre of yellow ON/OFF button. | 0.022 | 0.041 | 0.000 |
| `k5` | LCD frame, near end, lower corner. | 0.036 | 0.061 | 0.000 |
