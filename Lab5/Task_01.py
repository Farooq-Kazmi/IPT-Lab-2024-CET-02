# Task 1: Histogram Computation

import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage import data

# Load grayscale image from scikit-image
img = data.moon()

# Compute histogram using OpenCV
hist_cv = cv2.calcHist([img], [0], None, [256], [0, 256])

# Compute histogram using NumPy
hist_np, _ = np.histogram(img.ravel(), bins=256, range=(0, 256))

# Verify both methods give the exact same counts
print("Image shape:", img.shape, "| Data type:", img.dtype)
print("Min intensity:", img.min(), "| Max intensity:", img.max())
print("Both histogram methods agree:", np.array_equal(hist_cv.ravel().astype(int), hist_np))

# Check pixel distribution to classify the image
total_pixels = img.size
dark_pct = np.sum(img < 85) / total_pixels * 100
mid_pct = np.sum((img >= 85) & (img <= 170)) / total_pixels * 100
bright_pct = np.sum(img > 170) / total_pixels * 100

print(f"Dark pixels (< 85): {dark_pct:.1f}%")
print(f"Mid-tone pixels (85 - 170): {mid_pct:.1f}%")
print(f"Bright pixels (> 170): {bright_pct:.1f}%")

# Analysis / conclusion printed clearly
print("\nAnalysis:")
print(
    "The moon image is mostly dark / low-to-medium contrast overall because a large "
    "portion of its pixels fall in the left-to-middle intensity range (many dark pixels "
    "from the space background and mid-gray pixels on the moon surface), with very few "
    "bright highlights near 255."
)

# Plot image alongside its histogram
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].imshow(img, cmap="gray", vmin=0, vmax=255)
ax[0].set_title("Grayscale Image (data.moon)")
ax[0].axis("off")

ax[1].plot(hist_cv, color="black")
ax[1].fill_between(range(256), hist_cv.ravel(), color="gray", alpha=0.4)
ax[1].set_title("Intensity Histogram")
ax[1].set_xlabel("Pixel Intensity (0 - 255)")
ax[1].set_ylabel("Number of Pixels")
ax[1].set_xlim(0, 255)

plt.tight_layout()
plt.show()
