# Week 1 assignment | Compare tile images

Complete `exercises/process_tile_folder.py`. The starter already accepts a folder path and finds supported image files.

## Your task

1. Open every PNG, JPG, or JPEG in the folder and skip files OpenCV cannot read.
2. Resize each image to a common width while keeping its proportions. Convert a copy to grayscale.
3. Run Canny on the grayscale image. For the supplied crack image, compare two threshold pairs such as 25/75 and 60/150.
4. Display or save the original, grayscale, and edge views together for each image. Label the views so someone else can understand them.

## What to hand in

- Your completed Python script.
- One output panel for each supplied example (clean, crack, and blowhole).
- Two or three sentences explaining what changed when you adjusted Canny and one edge that does not correspond to a defect.

## Check before sharing

From the Week-01 folder, use the Python environment you created in the learning guide.

- **Windows PowerShell:** `.\.venv\Scripts\python.exe exercises/process_tile_folder.py sample_images`
- **macOS or Linux:** `./.venv/bin/python exercises/process_tile_folder.py sample_images`

All three readable samples should appear, and their filenames should make the results easy to identify. The single-image example shows how to resize, convert, and display one image.
