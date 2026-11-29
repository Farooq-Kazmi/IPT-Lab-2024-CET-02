# Task 4: Manual Histogram Equalization

import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage import data

# Load grayscale image and make a low-contrast version
img = data.moon()
low_con = cv2.convertScaleAbs(img, alpha=0.4, beta=50)

# Manual histogram equalization using histogram and CDF (without cv2.equalizeHist)
hist, _ = np.histogram(low_con.ravel(), bins=256, range=(0, 256))
cdf = hist.cumsum()

# Mask zero values so the minimum non-zero CDF value is used for normalization
cdf_m = np.ma.masked_equal(cdf, 0)
cdf_m = (cdf_m - cdf_m.min()) * 255 / (cdf_m.max() - cdf_m.min())
lut = np.ma.filled(cdf_m, 0).astype(np.uint8)

# Apply lookup table to get equalized image
manual_eq = lut[low_con]

# Built-in OpenCV histogram equalization for verification
cv_eq = cv2.equalizeHist(low_con)

# Compute maximum absolute pixel difference (use int to avoid uint8 wrap-around)
max_diff = np.max(np.abs(manual_eq.astype(int) - cv_eq.astype(int)))
print("Maximum absolute pixel difference between manual and OpenCV equalization:", max_diff)

# Plot original, manual equalized, and OpenCV equalized images with histograms
items = [
    (low_con, "Low Contrast Input"),
    (manual_eq, "Manual Equalized (CDF)"),
    (cv_eq, "OpenCV equalizeHist"),
]

fig, ax = plt.subplots(3, 2, figsize=(10, 9))
for row, (im, title) in enumerate(items):
    ax[row, 0].imshow(im, cmap="gray", vmin=0, vmax=255)
    ax[row, 0].set_title(title)
    ax[row, 0].axis("off")

    ax[row, 1].hist(im.ravel(), bins=256, range=(0, 255), color="purple")
    ax[row, 1].set_title(f"Histogram: {title}")
    ax[row, 1].set_xlim(0, 255)

ax[2, 1].set_xlabel("Intensity (0 - 255)")
plt.tight_layout()
plt.show()
