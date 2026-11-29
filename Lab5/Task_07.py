# Task 7: Histogram Matching

import numpy as np
import matplotlib.pyplot as plt
from skimage import data
from skimage.exposure import match_histograms

# Load source and reference grayscale images
source = data.moon()
reference = data.camera()

# Match the histogram of source image to the reference image
matched = match_histograms(source, reference)
matched_uint8 = np.clip(matched, 0, 255).astype(np.uint8)

# Plot source, reference, and matched images alongside their histograms
images = [
    (source, "Source Image (moon)"),
    (reference, "Reference Image (camera)"),
    (matched_uint8, "Matched Result"),
]

fig, ax = plt.subplots(2, 3, figsize=(13, 7))
for col, (im, title) in enumerate(images):
    ax[0, col].imshow(im, cmap="gray", vmin=0, vmax=255)
    ax[0, col].set_title(title)
    ax[0, col].axis("off")

    ax[1, col].hist(im.ravel(), bins=256, range=(0, 255), color="teal")
    ax[1, col].set_title(f"Histogram: {title}")
    ax[1, col].set_xlim(0, 255)
    ax[1, col].set_xlabel("Intensity (0 - 255)")

ax[1, 0].set_ylabel("Number of Pixels")
plt.tight_layout()
plt.show()
