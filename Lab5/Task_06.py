# Task 6: Color Image Histogram Equalization (RGB vs. YCrCb)

import cv2
import matplotlib.pyplot as plt
from skimage import data

# Load RGB color image
rgb = data.astronaut()

# Method 1: Equalize R, G, and B channels separately
rgb_separate = rgb.copy()
for i in range(3):
    rgb_separate[:, :, i] = cv2.equalizeHist(rgb[:, :, i])

# Method 2: Convert to YCrCb and equalize only the Y (luminance) channel
ycrcb = cv2.cvtColor(rgb, cv2.COLOR_RGB2YCrCb)
ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])
rgb_y_only = cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2RGB)

# Explain why equalizing R, G, B separately causes color distortion
print("Why Equalizing R, G, B Separately Causes Color Distortion:")
print("- Color in an RGB image depends on the ratio between Red, Green, and Blue at each pixel.")
print("- Equalizing each channel independently applies three different intensity mappings, "
      "changing those R:G:B ratios and shifting hues (causing unnatural color tints).")
print("- Converting to YCrCb separates brightness (Y) from color information (Cr and Cb). "
      "Equalizing only Y improves contrast while preserving the original colors.")

# Plot original and both equalized color outputs
fig, ax = plt.subplots(1, 3, figsize=(13, 4.5))
ax[0].imshow(rgb)
ax[0].set_title("Original RGB")
ax[0].axis("off")

ax[1].imshow(rgb_separate)
ax[1].set_title("R, G, B Equalized Separately")
ax[1].axis("off")

ax[2].imshow(rgb_y_only)
ax[2].set_title("Only Y Channel Equalized (YCrCb)")
ax[2].axis("off")

plt.tight_layout()
plt.show()
