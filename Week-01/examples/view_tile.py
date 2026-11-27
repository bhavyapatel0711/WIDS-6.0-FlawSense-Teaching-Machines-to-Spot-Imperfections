"""Display the original, grayscale, and edge views of one image."""

import argparse
from pathlib import Path

import cv2
import matplotlib.pyplot as plt


def main():
    # Read the image path and optional output path from the terminal command.
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--save", type=Path, help="Save the panel instead of opening a window")
    args = parser.parse_args()

    # OpenCV reads color files in BGR order and returns None if it cannot read the file.
    image = cv2.imread(str(args.image))
    if image is None:
        parser.error(f"Could not read the image: {args.image}")

    # NumPy shape starts with height and width. OpenCV resize expects width first.
    # Scale the height by the same factor as the width to avoid stretching the tile.
    height, width = image.shape[:2]
    target_width = 320
    target_height = max(1, round(height * target_width / width))
    resized = cv2.resize(image, (target_width, target_height))
    # Convert to one brightness value per pixel before running Canny.
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    # The two Canny thresholds control which brightness changes become edges.
    # Try 60 and 150 to see how raising both thresholds changes the result.
    edges = cv2.Canny(gray, 25, 75)
    # Matplotlib expects RGB, so swap the channel order for the color display.
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

    # Show three views side by side with a fixed black-to-white scale for comparison.
    figure, axes = plt.subplots(1, 3, figsize=(9, 3), layout="constrained")
    axes[0].imshow(rgb)
    axes[1].imshow(gray, cmap="gray", vmin=0, vmax=255)
    axes[2].imshow(edges, cmap="gray", vmin=0, vmax=255)
    # zip pairs each panel with its title so one loop can label all three views.
    for axis, title in zip(axes, ("Original", "Grayscale", "Canny edges")):
        axis.set_title(title)
        axis.axis("off")

    # Use --save for a PNG output, or omit it to open an interactive plot window.
    if args.save:
        figure.savefig(args.save, dpi=140)
    else:
        plt.show()


if __name__ == "__main__":
    main()
