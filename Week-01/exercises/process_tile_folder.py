"""Week 1 starter. Complete the four TODO steps in process_image."""

import argparse
from pathlib import Path

import cv2

# Process only the image file types listed in the assignment.
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg"}


def process_image(path):
    # Read a single image as an array. If it is unreadable, skip it and keep going.
    image = cv2.imread(str(path))
    if image is None:
        print(f"Skipping unreadable file: {path.name}")
        return

    # TODO 1: Resize to a common width. Hint: image.shape gives height and width.
    # TODO 2: Convert to grayscale so Canny can work with one brightness value per pixel.
    # TODO 3: Compute a Canny edge image. Try two threshold pairs and compare the results.
    # TODO 4: Display or save a labeled panel using the single-image example.
    print(f"Loaded {path.name}: {image.shape}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()

    if not args.folder.is_dir():
        parser.error(f"Folder not found: {args.folder}")

    # Filter by extension and sort so files appear in a predictable order.
    image_paths = [
        path for path in sorted(args.folder.iterdir())
        if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES
    ]
    if not image_paths:
        parser.error("No PNG or JPEG images found in the folder")

    # Call the same function for each image instead of repeating the processing code.
    for path in image_paths:
        process_image(path)


if __name__ == "__main__":
    main()
