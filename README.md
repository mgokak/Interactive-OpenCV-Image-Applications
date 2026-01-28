# Interactive Image Processing Applications with OpenCV

## Overview

This repository contains **small interactive computer vision applications** built using **OpenCV and Python**.  
The focus is on **hands-on image manipulation**, **real-time interaction**, and **user-controlled visual effects** rather than deep learning.

---

## 1) Blemish Removal  
**File:** `blemishRemoval.py`

This script implements **manual blemish removal** on an image using OpenCV.  
A small region around a selected pixel is smoothed to reduce visible blemishes.

### Code snippets from the file

```python
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
```

```python
best_ = cv2.medianBlur(roi, 5)
image[y1:y2, x1:x2] = best_
```

### What this does
- Converts the image to grayscale for processing
- Applies median filtering to a selected region
- Replaces the blemished area with a smoothed patch

---

## 2) Chroma Keying (Green Screen Effect)  
**File:** `chromaKeying.py`

This script implements **chroma keying**, commonly used in green-screen effects.  
The background is removed based on color thresholds and replaced with another image.

### Code snippets from the file

```python
hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
```

```python
mask = cv2.inRange(hsv, lower_green, upper_green)
result = cv2.bitwise_and(frame, frame, mask=mask)
```

### What this does
- Converts video frames to HSV color space
- Creates a mask for the green background
- Removes the background using bitwise operations

---

## 3) Face Annotation  
**File:** `face_annotation.ipynb`

This notebook demonstrates **face annotation on images**, where detected face regions are visually marked.

### What this notebook does
- Loads images using OpenCV
- Draws bounding boxes around faces
- Annotates images for visualization and analysis

---

## 4) Instagram-Style Filters  
**File:** `Instagram_filters.ipynb`

This notebook explores **simple image filters inspired by social media applications**.

### What this notebook does
- Applies color transformations and effects
- Modifies brightness and contrast
- Produces visually enhanced versions of images

---

## 5) Trackbar-Based Image Control  
**File:** `TrackBarControl_HW.ipynb`

This notebook demonstrates **interactive image control using trackbars**.

### What this notebook does
- Uses OpenCV trackbars for real-time parameter adjustment
- Allows dynamic control of image properties
- Shows how user input affects image processing results

---


## Author

**Manasa Vijayendra Gokak**  
Graduate Student – Data Science  

