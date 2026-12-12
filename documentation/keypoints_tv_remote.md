# 3D Keypoint Model: `tv_remote`

- **Object:** TV Remote Control
- **TF Frame Name:** `tv_remote`
- **Detection Method:** Keypoints (`solvePnP`)
- **Overall Dimensions (cm):** Length: `19.8` | Width: `5.0` | Height: `0.8` (front thin edge) to `2.2` (widest rear bulge)
- **Coordinate Frame Origin (`k0`):** Bottom-left corner of the black casing under the Power button resting on the table (`+X` right across width, `+Y` forward toward top edge, `+Z` vertically upward).

| Keypoint | Description (Labeller Target) | x (m) | y (m) | z (m) |
| :--- | :--- | :---: | :---: | :---: |
| `k0` | Bottom-left corner of the black casing under the Power button resting on the table (directly under `k3`). Origin. | 0.000 | 0.000 | 0.000 |
| `k1` | Bottom-right corner of the black casing under the Source button resting on the table (directly under `k2`). | 0.050 | 0.000 | 0.000 |
| `k2` | Top-right corner of the silver face next to the Source button. | 0.050 | 0.000 | 0.008 |
| `k3` | Top-left corner of the silver face next to the Power button. | 0.000 | 0.000 | 0.008 |
| `k4` | Left edge of the silver face aligned with the bottom of the DMP Zoom button right when it starts to curve. | 0.000 | 0.178 | 0.022 |
| `k5` | Right edge of the silver face aligned with the bottom of the Exit button right when it starts to curve. | 0.050 | 0.178 | 0.022 |
