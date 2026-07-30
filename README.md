# vesicle_colocalization_quantifier

Interactive **two-channel vesicle co-localization** for microscopy images.

Load two channels (for example a green vesicle marker and a red target marker), dial in
per-channel thresholds, and the app detects contours in each and computes the
**pixel-level overlap** between them — reporting contour counts, the number of overlap
regions, and the fraction of each channel that co-localizes with the other. Overlap
regions are drawn back onto the composite image in yellow, so every scored vesicle can
be checked by eye.

Built for biologists who need reproducible co-localization counts without writing code.

## Install & run

**Most people: just use the launcher — no typing.**

- **macOS:** in the `launchers` folder, double-click **`Launch Vesicle Colocalization.command`**
- **Windows:** double-click **`launchers\Launch Vesicle Colocalization.bat`**

The first launch sets everything up on its own — Python, the app, and OpenCV (it needs
[Miniforge](https://conda-forge.org/download/) — a free, one-time install; brand new to
this? see the [install-from-scratch guide](docs/INSTALL.md)); after that it opens
straight away. Step-by-step, including how to download the code:
**[getting started](docs/getting_started.md)**.

This is a **public** repository, so nothing here needs a GitHub account.

<details>
<summary><b>Prefer the command line?</b> — conda or pip</summary>

```bash
# conda (its Python includes the GUI toolkit, and OpenCV comes from conda-forge):
conda env create -f environment.yml
conda activate vesicle_coloc
vesicle-coloc-gui

# or plain pip, from a clone (needs a Python that already has tkinter):
pip install -e .
```

Requires Python ≥ 3.9, `numpy`, and `opencv-python`.

</details>

## What it does

- **Independent per-channel thresholding** — separate low / mid / high sliders for
  channel 1 and channel 2, so a dim channel and a bright one can each be dialed in
  without compromising the other.
- **Contour area and line-width bounds** — minimum and maximum contour areas keep noise
  speckles from being counted as vesicles while still catching small, legitimate puncta.
- **Pixel-level overlap** — boolean masks are built from each channel's contour set and
  intersected, so overlap is measured per pixel, not by bounding box.
- **Yellow overlap contours** — intersection regions are drawn on the composite overlay
  for immediate visual confirmation.
- **Quantitative metrics** — `total1`, `total2`, `overlap_count`, `frac1`, `frac2`.
- **CSV export** — per-image metric rows, so a directory of image pairs can be processed
  and aggregated without leaving the GUI.
- **Timestamped run log** — every parameter used, written alongside the outputs.

## Example data

`examples/` holds a three-image set (two channels plus their overlay) taken from the
lab's own imaging, enough to try the whole pipeline end to end.

## Layout

```
src/vesicle_coloc/    the application (gui.py) -> vesicle-coloc / vesicle-coloc-gui
launchers/            double-click launchers (macOS .command, Windows .bat)
examples/             sample two-channel input images
docs/                 install and getting-started guides
tests/                packaging smoke tests
```

## Provenance

Extracted from `vesicle_coloc_overlap_v2_1.py`, previously staged on the Isom Lab
website. The analysis code is unchanged — packaging added a `main()` entry point and
relicensed the file header from MPL-2.0 to MIT to match the rest of the lab's tools.

The version used for the associated manuscript is preserved at the
[`nature-code-2026`](https://github.com/dangerisom/Isom-Lab/tree/nature-code-2026) tag
of the website repository, and archived at Zenodo
([10.5281/zenodo.21175708](https://doi.org/10.5281/zenodo.21175708)).

## License

MIT © Daniel G. Isom (Isom Lab)
