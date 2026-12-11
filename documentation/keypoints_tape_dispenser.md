# 3D Keypoint Model: `tape_dispenser`

- **Object:** Tape Dispenser
- **TF Frame Name:** `tape_dispenser`
- **Detection Method:** Keypoints (`solvePnP`)
- **Overall Dimensions (cm):** Length: `17.0` | Smaller Width (front): `6.8` | Widest Width (rear): `8.1` | Height: `11.5`
- **Coordinate Frame Origin (`k0`):** Left end of the serrated metal blade (front corner of its top face) (`+X` right across blade, `+Y` backward toward wheel housing, `+Z` vertically upward).

| Keypoint | Description (Labeller Target) | x (m) | y (m) | z (m) |
| :--- | :--- | :---: | :---: | :---: |
| `k0` | Left end of the serrated blade (front corner of its top face). Origin. | 0.000 | 0.000 | 0.000 |
| `k1` | Right end of the serrated blade (front corner of its top face). | 0.032 | 0.000 | 0.000 |
| `k2` | Left wall: where the shiny crease line across the top meets the wall's outer edge (the V corner in side view). | 0.006 | 0.030 | 0.033 |
| `k3` | Right wall: where the shiny crease line across the top meets the wall's outer edge (the V corner in side view). | 0.049 | 0.030 | 0.031 |
| `k4` | Left wall, rear-bottom corner (slanted rear edge meets the interior base). | 0.010 | 0.158 | 0.098 |
| `k5` | Right wall, rear-bottom corner (slanted rear edge meets the interior base). | 0.038 | 0.158 | 0.098 |
