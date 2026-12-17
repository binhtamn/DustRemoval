# Batch Dust Spot Remover

A free Python script that automatically finds and removes dust spots from a whole folder of photos. It's built for spots that show up in **different places on every photo**, where you can't copy one set of fixes to all of them.

For each photo, the script:

1. Estimates what the clean background should look like.
2. Finds small spots that are much darker or lighter than the area around them.
3. Keeps only small, roughly round spots, so edges, text and long lines are left alone.
4. Fills each spot in from its surroundings, using OpenCV's built-in fill tool (called "inpainting").
5. Saves a cleaned copy and a mask image that shows exactly what was removed.

The script never changes your original photos.


## Example

![Before and after dust removal](Before%20and%20after.png)


---

## Folder layout

```
dust-cleaner/
├── dustremoval.py     # the script
├── photos/           # put your original photos here
├── cleaned/          # cleaned copies (created automatically)
└── masks/            # white marks = what was removed (created automatically)
```

Supported formats: `.jpg`, `.jpeg`, `.png`, `.tif` and `.tiff`

---

## Requirements

- Python 3.8 or later
- `opencv-python`
- `numpy`

---

## Installation (Windows)

Open **PowerShell** in the `dust-cleaner` folder and run:

```
python -m pip install opencv-python numpy
```

Check that it worked:

```
python -c "import cv2; print(cv2.__version__)"
```

If you see a version number (for example `4.10.0`), you're ready to go.

> **Tip:** Always use `python -m pip` rather than plain `pip`. That way the libraries go into the same Python that runs the script.

### Mac / Linux

```
python3 -m pip install opencv-python numpy
```

---

## Usage

1. Copy your photos into the `photos` folder.
2. Run:
   ```
   python dustremoval.py
   ```
3. Your cleaned photos appear in `cleaned`. Check the `masks` folder to see what was detected.

**Start with a test batch.** Run the script on 5–10 sample photos first and check the results before you process the whole collection.

---

## Settings

Change these at the top of `dustremoval.py`:

| Setting | Default | What it does |
|---|---|---|
| `MODE` | `"both"` | `"dark"` for camera sensor dust, `"light"` for white specks on scanned film or prints, `"both"` for either |
| `THRESH` | `25` | How much darker or lighter than its surroundings a spot must be to count as dust. Higher = removes less. |
| `MIN_AREA` | `3` | Smallest spot size, in pixels |
| `MAX_AREA` | `400` | Largest spot size, in pixels. Raise it for high-resolution images. |
| `BLUR` | `31` | Size of the area used to estimate the background. Must be an **odd** number, bigger than your largest spot. |
| `IN_DIR` / `OUT_DIR` / `MASK_DIR` | `photos` / `cleaned` / `masks` | Input and output folders |

---

## Tuning guide

| Problem | Fix |
|---|---|
| Real detail is removed (eyes, stars, birds, texture) | Raise `THRESH` to 35–50, or lower `MAX_AREA` |
| Dust is missed | Lower `THRESH` to 15–20 |
| Large spots are missed | Raise `MAX_AREA`, and raise `BLUR` (keep it odd) |
| Only dark spots, or only light spots, need removing | Set `MODE` to `"dark"` or `"light"` |

Check the `masks` folder after every change.

---

## Troubleshooting

| Error / symptom | Cause | Fix |
|---|---|---|
| `No module named 'cv2'` | OpenCV isn't installed in the Python running the script | `python -m pip install opencv-python numpy` |
| `The term 'py' is not recognized…` | The `py` command isn't installed on your PC | Use `python` instead of `py` |
| `python is not recognized…` or the Microsoft Store opens | Python isn't installed, or Windows can't find it | Install Python from python.org and tick **"Add python.exe to PATH"**, then reopen PowerShell |
| `pip is not recognized` | pip is missing | `python -m ensurepip --upgrade` |
| Access denied / permissions error | You can't install for all users on this PC | Add `--user` to the end of the install command |
| Running from **VS Code** and the error persists | VS Code is using a different Python | Press **Ctrl+Shift+P**, choose **Python: Select Interpreter** and pick the Python you installed into |
| Using **Anaconda** | Anaconda manages its own Python | `conda install -c conda-forge opencv` in the Anaconda Prompt |
| `pip install cv2` fails | `cv2` isn't the package name | Install `opencv-python`. The script imports it as `cv2`. |
| `Skipped (unreadable): …` | The file is corrupt or in an unsupported format | Convert it to JPG, PNG or TIFF |
| Installs are blocked on a work laptop | Company policy | Ask IT to install Python with `opencv-python` and `numpy` |

---

## Limitations

- **Scratches:** long, thin scratches are left alone on purpose, because the shape check only keeps round spots. Fix those by hand in an editor such as Photoshop.
- **Bit depth:** 16-bit TIFFs are saved as 8-bit.
- **JPEG quality:** JPEGs are saved again, which adds a little extra compression.
- **Busy areas:** spots on detailed backgrounds (foliage, fabric) may still need a manual touch-up. Plain areas like sky and walls clean up best.
- **False positives:** small real features (freckles, distant birds, stars) can be mistaken for dust. Check the masks and tune `THRESH` and `MAX_AREA`.
