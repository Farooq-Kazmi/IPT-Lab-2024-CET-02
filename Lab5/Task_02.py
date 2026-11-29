# Task 2: Brightness and Contrast Analysis

import cv2
import matplotlib.pyplot as plt
from skimage import data

# Load grayscale image
img = data.moon()

# Create three modified versions using different alpha (contrast) and beta (brightness)
bright = cv2.convertScaleAbs(img, alpha=1.0, beta=60)     # Shift brighter (+60)
dark = cv2.convertScaleAbs(img, alpha=1.0, beta=-60)      # Shift darker (-60)
low_con = cv2.convertScaleAbs(img, alpha=0.4, beta=50)    # Narrow contrast range

# Print explanation of how each change affects the histogram
print("Brightness and Contrast Effects on the Histogram:")
print("1. alpha=1.0, beta=+60 (Brighter): The histogram shifts to the right toward 255, "
      "and very bright pixels clip at 255.")
print("2. alpha=1.0, beta=-60 (Darker): The histogram shifts to the left toward 0, "
      "and dark background pixels pile up/clip at 0.")
print("3. alpha=0.4, beta=+50 (Low Contrast): The histogram compresses (narrows) into a "
      "smaller middle range instead of spreading from 0 to 255.")

# Plot all versions and their histograms
images = [
    (img, "Original (alpha=1.0, beta=0)"),
    (bright, "Brighter (alpha=1.0, beta=+60)"),
    (dark, "Darker (alpha=1.0, beta=-60)"),
    (low_con, "Low Contrast (alpha=0.4, beta=+50)"),
]

fig, ax = plt.subplots(4, 2, figsize=(10, 12))
for row, (im, title) in enumerate(images):
    ax[row, 0].imshow(im, cmap="gray", vmin=0, vmax=255)
    ax[row, 0].set_title(title)
    ax[row, 0].axis("off")

    ax[row, 1].hist(im.ravel(), bins=256, range=(0, 255), color="steelblue")
    ax[row, 1].set_title(f"Histogram: {title}")
    ax[row, 1].set_xlim(0, 255)
    ax[row, 1].set_ylabel("Pixels")

ax[3, 1].set_xlabel("Intensity (0 - 255)")
plt.tight_layout()
plt.show()
