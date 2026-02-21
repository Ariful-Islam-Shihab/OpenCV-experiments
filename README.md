# OpenCV Course Exercises (Python)

A small collection of scripts and Jupyter notebooks created while following the **OpenCV University – Free OpenCV Course**:
- Course page: https://opencv.org/university/free-opencv-course/

This repo is meant for learning and experimenting (camera access, basic filtering, face detection, tracking, panoramas, HDR, etc.).

## Contents

### Python scripts
- `accessing_camera.py` — Opens a webcam/video source and displays a live preview.
- `image_filtering(Edge_detection).py` — Live camera filters (preview/blur/Canny/features) controlled by keyboard shortcuts.
- `writing_video.py` — Captures frames from a camera/video, writes to `output.avi` and `output.mp4`, then plays back the saved video.
- `face_detection.py` — Real-time face detection using OpenCV DNN (Caffe SSD face detector). Downloads course assets if missing.

### Notebooks
- `OPENCV2.ipynb`
- `Image_Manipulations.ipynb`
- `Image_Enhancement.ipynb`
- `Image_annotation.ipynb`
- `Image_Alignment.ipynb`
- `Object_Detection.ipynb`
- `Object_Tracking.ipynb`
- `Panoramas.ipynb`
- `HDR_IMAGING.ipynb`
- `pose_detection.ipynb`

## Requirements

- Python 3.9+ (3.10/3.11 works well)
- Windows/macOS/Linux
- A webcam (optional, but recommended for the live demos)

Python packages:
- `opencv-python`
- `numpy`
- `matplotlib` (used by `writing_video.py`)
- `jupyter` (for notebooks)

## Setup (Windows)

From the repo folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install opencv-python numpy matplotlib jupyter
```

If you need extra OpenCV modules (varies by notebook), try:

```powershell
pip install opencv-contrib-python
```

## Running the scripts

### Camera preview

```powershell
python accessing_camera.py
```

Press `Esc` to quit.

Use a different source (for example a video file):

```powershell
python accessing_camera.py path\to\video.mp4
```

### Live filters (blur / Canny / features)

```powershell
python "image_filtering(Edge_detection).py"
```

Keys:
- `P` = preview
- `B` = blur
- `C` = Canny edges
- `F` = feature points
- `Q` = quit

### Write video to disk

```powershell
python writing_video.py
```

This writes `output.avi` and `output.mp4` in the repo root.

### Face detection (DNN)

```powershell
python face_detection.py
```

Press `Esc` to quit.

Notes:
- On first run, the script downloads a ZIP of course assets into the current folder.
- It expects the following files to be present after extraction:
  - `deploy.prototxt`
  - `res10_300x300_ssd_iter_140000_fp16.caffemodel`

## Working with notebooks

In VS Code:
1. Install the VS Code extensions **Python** and **Jupyter**.
2. Open any `.ipynb` file.
3. Select your `.venv` kernel.

Or from the terminal:

```powershell
jupyter notebook
```

## Troubleshooting

- **Webcam not found / black screen**: close other apps using the camera, then retry. Some systems use camera index `0` or `1`.
- **OpenCV import error**: ensure your venv is activated and `pip show opencv-python` shows it installed.
- **DNN model files missing** (face detection): re-run `face_detection.py` and confirm the assets ZIP was downloaded/extracted.

## Attribution

These files were created while studying the OpenCV University free course.
All third‑party models/datasets remain the property of their respective owners.
