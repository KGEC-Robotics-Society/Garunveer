# import matplotlib.pyplot as plt
# import matplotlib.patches as patches

# # Create a figure and axis
# fig, ax = plt.subplots(figsize=(8, 8))
# ax.set_xlim(-10, 10)
# ax.set_ylim(-10, 10)

# # Draw coordinate axes
# ax.arrow(0, 0, 0, 9, head_width=0.3, head_length=0.5, fc='black', ec='black')  # Z-axis
# ax.text(0.2, 9.5, 'Z', fontsize=12)
# ax.arrow(0, 0, 9, 0, head_width=0.3, head_length=0.5, fc='black', ec='black')  # X-axis
# ax.text(9.5, 0.2, 'T', fontsize=12)

# # Draw cameras (rectangles)
# camera_left = patches.Rectangle((-6, -1), 2, 2, fill=None, edgecolor='black', linewidth=1.5)
# camera_right = patches.Rectangle((4, -1), 2, 2, fill=None, edgecolor='black', linewidth=1.5)
# ax.add_patch(camera_left)
# ax.add_patch(camera_right)
# ax.text(-5, -2, 'Left Camera', fontsize=10, ha='center')
# ax.text(5, -2, 'Right Camera', fontsize=10, ha='center')

# # Draw left and right image planes
# image_plane_left = patches.Rectangle((-7, 4), 6, 3, fill=None, edgecolor='black', linestyle='--')
# image_plane_right = patches.Rectangle((1, 4), 6, 3, fill=None, edgecolor='black', linestyle='--')
# ax.add_patch(image_plane_left)
# ax.add_patch(image_plane_right)
# ax.text(-4, 7.5, 'Left Camera Image', fontsize=10, ha='center')
# ax.text(4, 7.5, 'Right Camera Image', fontsize=10, ha='center')

# # Draw object point in space
# ax.plot(1, 8, 'o', color='black')  # Point P
# ax.text(0.2, 8.2, 'P', fontsize=12)

# # Draw projections onto image planes
# ax.arrow(1, 8, -4, -3, head_width=0.2, head_length=0.3, fc='orange', ec='orange')  # Left projection
# ax.text(-4.5, 5, 'PL', fontsize=10, color='orange')
# ax.arrow(1, 8, 4, -3, head_width=0.2, head_length=0.3, fc='orange', ec='orange')  # Right projection
# ax.text(4.5, 5, 'PR', fontsize=10, color='orange')

# # Indicate disparities (n1, n2)
# ax.arrow(-4, 5, -1, 0, head_width=0.2, head_length=0.3, fc='red', ec='red')  # n1
# ax.text(-5.5, 5.2, 'n1', fontsize=10, color='red')
# ax.arrow(4, 5, 1, 0, head_width=0.2, head_length=0.3, fc='red', ec='red')  # n2
# ax.text(5.5, 5.2, 'n2', fontsize=10, color='red')

# # Final adjustments
# ax.set_aspect('equal', adjustable='datalim')
# ax.axis('off')  # Turn off axis
# plt.title("Stereo Vision Diagram", fontsize=14)

# plt.savefig("stereo_vision_diagram.png", dpi=300, transparent=True, bbox_inches='tight')

import matplotlib.pyplot as plt
import numpy as np

# Initialize the figure
fig, ax = plt.subplots(figsize=(8, 8))

# Draw the cameras
ax.add_patch(plt.Rectangle((-2, -2), 0.4, 0.4, edgecolor="black", facecolor="none", lw=2))
ax.text(-2, -2.5, "Left Camera", ha="center", fontsize=10)
ax.add_patch(plt.Rectangle((2, -2), 0.4, 0.4, edgecolor="black", facecolor="none", lw=2))
ax.text(2, -2.5, "Right Camera", ha="center", fontsize=10)

# Draw the left and right camera images
ax.add_patch(plt.Rectangle((-1.5, 2), 1.5, 1, edgecolor="black", linestyle="--", facecolor="none"))
ax.text(-1.75, 3.2, "Left Camera Image", ha="center", fontsize=10)
ax.add_patch(plt.Rectangle((0.25, 2), 1.5, 1, edgecolor="black", linestyle="--", facecolor="none"))
ax.text(1, 3.2, "Right Camera Image", ha="center", fontsize=10)

# Draw the coordinate axes at bottom left
ax.arrow(-4, -3.5, 0.5, 0, head_width=0.2, head_length=0.2, fc="black", ec="black", lw=1.5)
ax.arrow(-4, -3.5, 0, 0.5, head_width=0.2, head_length=0.2, fc="black", ec="black", lw=1.5)
ax.text(-3.5, -3.5, "T", fontsize=10, ha="left", va="center")
ax.text(-4, -2.7, "Z", fontsize=10, ha="center", va="center")

# Draw the point P closer to the right camera and farther from the images
ax.plot(1.2, 5, "ko")  # Point P
ax.text(1.4, 5, "P", fontsize=10, va="bottom")

# Draw rays from the cameras to P
ax.arrow(-1.5, 2.5, 2.7, 2.5, head_width=0.15, head_length=0.3, fc="orange", ec="orange", lw=1.5)
ax.arrow(1.75, 2.5, -0.55, 2.5, head_width=0.15, head_length=0.3, fc="orange", ec="orange", lw=1.5)

# Draw distances n1 and n2 starting from the top left of each image
ax.arrow(-1.5, 3, 0.7, 0, head_width=0.1, head_length=0.1, fc="red", ec="red", lw=1.5)
ax.text(-1.15, 3.1, "n1", fontsize=10, color="red")
ax.arrow(0.25, 3, 0.7, 0, head_width=0.1, head_length=0.1, fc="red", ec="red", lw=1.5)
ax.text(0.6, 3.1, "n2", fontsize=10, color="red")

# Label the disparity
ax.text(1.1, 3.5, "Disparity", fontsize=10, color="blue")

# Set limits and aspect
ax.set_xlim(-5, 5)
ax.set_ylim(-4, 6)
ax.set_aspect("equal")
ax.axis("off")

# Save the image
plt.savefig("modified_stereo_vision_diagram.png", dpi=300, transparent=True, bbox_inches="tight")
