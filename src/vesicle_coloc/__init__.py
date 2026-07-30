"""vesicle_coloc — two-channel vesicle co-localization from microscopy images.

An interactive Tkinter application: load two channels, set per-channel thresholds,
detect contours (OpenCV), and quantify the pixel-level overlap between them. Reports
contour counts per channel, the number of overlap regions, and the fraction of each
channel that co-localizes with the other, and writes annotated overlays plus a
timestamped log of every parameter used.
"""

__version__ = "1.0.0"
