# Pothole Annotation Tool

An interactive YOLO-format annotation tool for creating bounding box labels for pothole detection datasets.

## Overview

This is a Jupyter notebook-based application that allows you to manually annotate images by drawing bounding boxes. The tool automatically converts your annotations to YOLO format and saves them as `.txt` files, making them compatible with popular object detection frameworks like YOLOv5, YOLOv8, and others.

## Features

- **Interactive Annotation**: Draw bounding boxes on images using mouse click and drag
- **Letterbox Resizing**: All images displayed at fixed size (800x600) while maintaining aspect ratio
- **Live Preview**: See bounding box in real-time as you draw
- **Coordinate Conversion**: Automatic conversion from canvas coordinates to original image coordinates
- **YOLO Format Export**: Annotations saved in normalized YOLO format (class_id, x_center, y_center, width, height)
- **Navigation Controls**: Move between images, skip, undo, and quit easily
- **Automatic Folder Creation**: Creates labels folder if it doesn't exist

## Project Structure

```
Annotation Project/
├── annotation_tool.ipynb       # Main Jupyter notebook
├── README.md                    # This file
└── dataset/
    ├── images/                  # Place your images here
    └── labels/                  # Generated YOLO annotation files
```

## Setup

1. **Place your images** in the `dataset/images/` folder
2. **Open** `annotation_tool.ipynb` in Jupyter Notebook or VS Code
3. **Run all cells** to start the annotation interface

## Usage

### Configuration (Cell 2)

Edit these variables before running:

```python
IMG_DIR = "dataset/images"      # Path to unannotated images
LBL_DIR = "dataset/labels"      # Where YOLO labels will be saved
CLASS_ID = 0                    # YOLO class number (0 for first class)
CLASS_NAME = "pothole"          # Human-readable class name
DISPLAY_WIDTH = 800             # Display canvas width
DISPLAY_HEIGHT = 600            # Display canvas height
```

### Keyboard Controls

| Key              | Action                                 |
| ---------------- | -------------------------------------- |
| **Click & Drag** | Draw bounding box                      |
| **s**            | Save annotation and move to next image |
| **n**            | Skip current image without saving      |
| **p**            | Go to previous image                   |
| **r**            | Reset (clear current box)              |
| **q**            | Quit annotation tool                   |

### Workflow

1. Run the notebook to open the annotation window
2. Draw a bounding box around the pothole by clicking and dragging
3. Press **s** to save the annotation and move to the next image
4. Repeat until all images are annotated or skipped
5. Press **q** to exit

## Output Format

Annotations are saved as `.txt` files in `dataset/labels/` with the same name as the image (e.g., `image01.jpg` → `image01.txt`).

### YOLO Format

Each line in a label file contains:

```
<class_id> <x_center> <y_center> <width> <height>
```

Where:

- `class_id`: Class number (0 for pothole)
- `x_center`, `y_center`: Normalized center coordinates (0.0 to 1.0)
- `width`, `height`: Normalized box dimensions (0.0 to 1.0)

**Example:**

```
0 0.456789 0.234567 0.123456 0.098765
```

## Requirements

- Python 3.6+
- OpenCV (`cv2`)
- NumPy

## Notes

- Images are displayed at fixed 800x600 size for consistent annotation experience
- Aspect ratio is preserved (black padding added if needed)
- Supports `.jpg`, `.jpeg`, and `.png` formats
- Bounding boxes are automatically clipped to image boundaries
- You can draw boxes in any direction (left-to-right or right-to-left)

## Tips for Best Results

- Ensure images are in a single folder without subdirectories
- Use consistent lighting and image quality for better model training
- Annotate multiple objects per image if needed (edit code to append instead of write)
- Review saved labels for accuracy before training

## Troubleshooting

**No images found**: Check that `dataset/images/` folder exists and contains images

**Can't see the window**: Make sure you're running on a system with display support (not SSH)

**Labels not saving**: Check folder permissions and ensure `dataset/labels/` is writable
