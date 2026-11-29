# Task 3: Contrast Stretching

import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage import data


def stretch(img, low_pct, high_pct):
    """Stretch image intensities using percentile bounds low_pct and high_pct."""
    lo, hi = np.percentile(img, (low_pct, high_pct))
    if hi == lo:
        return img.copy()
    stretched = np.clip((img - lo) * 255.0 / (hi - lo), 0, 255).astype(np.uint8)
    return stretched


# Load grayscale image and create a low-contrast version for testing
img = data.moon()
low_con = cv2.convertScaleAbs(img, alpha=0.4, beta=50)

# Test contrast stretching with (2, 98) and (0, 100)
stretched_2_98 = stretch(low_con, 2, 98)
stretched_0_100 = stretch(low_con, 0, 100)

# Print comparison statistics
print("Low-contrast input  -> min:", low_con.min(), "max:", low_con.max(), f"std: {low_con.std():.2f}")
print("Stretch (0, 100)    -> min:", stretched_0_100.min(), "max:", stretched_0_100.max(), f"std: {stretched_0_100.std():.2f}")
print("Stretch (2, 98)     -> min:", stretched_2_98.min(), "max:", stretched_2_98.max(), f"std: {stretched_2_98.std():.2f}")

print("\nComparison:")
print("- (0, 100) maps the exact minimum and maximum pixel values to 0 and 255, "
      "so outlier pixels can limit how much the main image contrast spreads.")
print("- (2, 98) ignores the bottom 2% and top 2% extreme pixels (clipping them to 0 and 255), "
      "giving stronger contrast across the main details.")

# Plot low-contrast image vs both stretched outputs with histograms
results = [
    (low_con, "Low Contrast Input"),
    (stretched_0_100, "Stretched (0, 100)"),
    (stretched_2_98, "Stretched (2, 98)"),
]

fig, ax = plt.subplots(3, 2, figsize=(10, 9))
for row, (im, title) in enumerate(results):
    ax[row, 0].imshow(im, cmap="gray", vmin=0, vmax=255)
    ax[row, 0].set_title(title)
    ax[row, 0].axis("off")

    ax[row, 1].hist(im.ravel(), bins=256, range=(0, 255), color="darkgreen")
    ax[row, 1].set_title(f"Histogram: {title}")
    ax[row, 1].set_xlim(0, 255)

ax[2, 1].set_xlabel("Intensity (0 - 255)")
plt.tight_layout()
plt.show()
