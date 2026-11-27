"""Pillow: image creation and editing.
Use case: resizing, cropping and saving images.
Install: pip install pillow
"""
from PIL import Image

image = Image.new("RGB", (160, 100), color="lightblue")
image.thumbnail((80, 80))
image.save("sample_thumbnail.png")
print("Created sample_thumbnail.png with size:", image.size)
