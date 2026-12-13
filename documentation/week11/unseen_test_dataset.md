# Unseen Test Dataset Capture and Validation

## Contribution

Member 1 - Raspberry Pi image acquisition, test dataset
preparation, archive validation and transfer to Member 2.

## Capture Configuration

- Camera resolution: 640 x 480 pixels.
- Capture interval: 5 seconds.
- Capture method: Lecturer-provided capture_images.py script.
- Images captured separately from the training dataset.

## Dataset Inventory

| Category | Images |
|---|---:|
| TV remote | 5 |
| AC remote | 5 |
| Tape dispenser | 2 |
| Mixed objects | 5 |
| Total | 17 |

## Capture Commands

python3 capture_images.py --name unseen_tv_remote --count 5 --interval 5

python3 capture_images.py --name unseen_ac_remote --count 5 --interval 5

python3 capture_images.py --name unseen_tape_dispenser --count 2 --interval 5

python3 capture_images.py --name unseen_mixed --count 5 --interval 5

## Archive Preparation

Archive name: Unseen_Test_Images.zip

Archive creation command:

zip -r ~/Unseen_Test_Images.zip unseen_tv_remote unseen_ac_remote unseen_tape_dispenser unseen_mixed

Archive integrity verification:

unzip -t ~/Unseen_Test_Images.zip

## Validation Results

- Total captured images: 17.
- Archive size: approximately 1.5 MB.
- ZIP integrity test: PASSED.
- Original camera image resolution preserved.
- Archive transferred to Member 2.

## Purpose

The unseen images provide independent test inputs for
markerless keypoint detection and offline pose estimation.

Member 2 is responsible for offline model inference and
PnP evaluation using the supplied test images.

## Limitations

- Exact physical camera-to-object distances remain unverified.
- Offline keypoint detection and pose accuracy results are pending.
- Archive integrity does not establish model accuracy.
