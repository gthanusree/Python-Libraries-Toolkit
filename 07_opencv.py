"""OpenCV: computer-vision tools.
Use case: loading, processing and analysing images.
Install: pip install opencv-python
"""
import cv2
import numpy as np

# Create a small sample image in memory (no external image required).
image = np.zeros((100, 100, 3), dtype=np.uint8)
image[:] = (40, 160, 220)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
print("Original image shape:", image.shape)
print("Grayscale image shape:", gray.shape)
