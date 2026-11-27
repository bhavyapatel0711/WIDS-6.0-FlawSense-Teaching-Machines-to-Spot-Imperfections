# Week 1 | Python, NumPy, and OpenCV

**Time:** 10 hours, including the mentor session.  
**Goal:** Write a Python script that processes a folder of tile images and shows the original, grayscale, and edge views for each readable image.

## 1. Set up and work through the essentials

| Activity | Time |
|---|---:|
| Setup and Python refresher | 2 hours |
| NumPy and image arrays | 1.5 hours |
| OpenCV and the guided notebook | 3 hours |
| Folder processor assignment | 2.5 hours |
| Mentor session and review | 1 hour |

### Option A: Start in a browser

1. Download the [guided notebook](week01_image_processing.ipynb). On GitHub, open the file and select **Download raw file**.
2. In Google Colab, choose **File > Upload notebook** and select the downloaded file. You can also open it in Jupyter if you already use it.
3. Run the cells from top to bottom. The notebook generates its own practice images. If an import fails, follow the installation note in its first cell.

### Option B: Set up Python locally

Download or clone the resource pack, then open a terminal in the `Week-01` folder. Use the commands for your system. The example saves a PNG that you can open to check your setup.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe examples/view_tile.py sample_images/crack.png --save crack-preview.png
```

If the first command is unavailable and you have the Windows Python launcher, use `py -m venv .venv`.

**macOS or Linux**

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python examples/view_tile.py sample_images/crack.png --save crack-preview.png
```

The [requirements file](requirements.txt) installs NumPy for working with image arrays, OpenCV for image processing, and Matplotlib for viewing results. Keep using the same environment's Python for the exercise.

## 2. Watch these video sections and code along

| Topic | Watch | What to practice |
|---|---|---|
| Python variables and functions | [Harvard CS50P: Functions and Variables](https://www.youtube.com/watch?v=JP7ITIXGpHk). Focus on variables, defining functions, parameters, and return values. | Write a function that formats an image filename and its dimensions. |
| Python loops | [Harvard CS50P: Loops](https://video.cs50.io/-7xg8pGcP6w). Focus on the for-loop and list examples. | Loop over a short list of image filenames. |
| NumPy | [Keith Galli: Complete NumPy Tutorial](https://www.youtube.com/watch?v=GB9ByFAIAH4). Stop when the video moves beyond basic arrays and indexing into array initialization and later topics. | Inspect array shape and dtype, read one pixel, and crop a region using slices. |
| OpenCV | [Jason Dsouza and freeCodeCamp: OpenCV with Python](https://www.youtube.com/watch?v=oXlwWbU8l2o). Watch Reading Images and Video (still-image portion), Resizing and Rescaling, and Essential Functions (grayscale and Canny). | Load a tile, resize it, convert it to grayscale, and compare two Canny settings. |

Focus on the listed sections. The notebook uses Matplotlib for image display, which works in notebook environments without a separate OpenCV window.

## 3. Practice on tile images

1. Work through the [guided notebook](week01_image_processing.ipynb) and answer its short check questions.
2. Open the commented [single-image example](examples/view_tile.py). If you set up Python locally, run the setup command above and open `crack-preview.png`. Look at which edges come from the tile boundary and which come from the crack.
3. Complete the [assignment](ASSIGNMENT.md) using the [starter Python file](exercises/process_tile_folder.py) and the [three practice images](sample_images/).

The practice images are synthetic teaching examples. The edge views help you see changes in brightness, such as the tile boundary, surface texture, or an actual flaw. Compare those patterns before drawing any conclusions about defects.

## Quick references

- [NumPy beginner guide](https://numpy.org/doc/stable/user/absolute_beginners.html) for array shape, indexing, and slicing.
- [OpenCV Python geometric transformations](https://docs.opencv.org/4.x/da/d6e/tutorial_py_geometric_transformations.html) for resizing.
- [OpenCV Canny tutorial](https://docs.opencv.org/4.x/da/d22/tutorial_py_canny.html) for edge detection and the two thresholds.
- [Harvard CS50P course notes](https://cs50.harvard.edu/python/weeks/0/) if you prefer written explanations for Python.
