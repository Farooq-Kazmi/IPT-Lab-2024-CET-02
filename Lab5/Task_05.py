# Task 5: Global vs. Adaptive Histogram Equalization (CLAHE)

import cv2
import matplotlib.pyplot as plt
from skimage import data

# Load grayscale image
img = data.moon()

# Global histogram equalization
global_eq = cv2.equalizeHist(img)

# CLAHE with 3 clipLimit values (1.0, 2.0, 4.0) and 2 tileGridSize values ((8, 8), (16, 16))
clahe_1_8 = cv2.createCLAHE(clipLimit=1.0, tileGridSize=(8, 8)).apply(img)
clahe_2_8 = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(img)
clahe_4_8 = cv2.createCLAHE(clipLimit=4.0, tileGridSize=(8, 8)).apply(img)
clahe_2_16 = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(16, 16)).apply(img)

# Discussion printed to console
print("Comparison Discussion (Global equalizeHist vs. CLAHE):")
print("- Global equalizeHist stretches contrast across the entire image at once, which can "
      "over-brighten smooth regions and wash out local surface detail.")
print("- CLAHE with clipLimit=1.0 or 2.0 and tileGridSize=(8, 8) looks the most natural, "
      "enhancing local crater details without extreme brightness jumps.")
print("- When clipLimit is increased to 4.0 (or with smaller/more aggressive tiles like (16, 16)), "
      "noticeable grainy noise appears in uniform/smooth background areas (such as the dark sky "
      "and flat gray regions) because local noise gets amplified.")

# Plot all results for visual comparison
outputs = [
    (img, "Original Image"),
    (global_eq, "Global equalizeHist"),
    (clahe_1_8, "CLAHE (clip=1, tile=8x8)"),
    (clahe_2_8, "CLAHE (clip=2, tile=8x8)"),
    (clahe_4_8, "CLAHE (clip=4, tile=8x8)"),
    (clahe_2_16, "CLAHE (clip=2, tile=16x16)"),
]

fig, ax = plt.subplots(2, 3, figsize=(12, 8))
for idx, (im, title) in enumerate(outputs):
    r, c = divmod(idx, 3)
    ax[r, c].imshow(im, cmap="gray", vmin=0, vmax=255)
    ax[r, c].set_title(title)
    ax[r, c].axis("off")

plt.tight_layout()
plt.show()
