# Getting started with Vesicle Co-localization

Vesicle Co-localization quantifies two-channel vesicle overlap in microscopy images.

Everything the lab tools have in common — downloading, launching, updating, and what
to do when something goes wrong — is on one shared page: **[Getting started with a lab
tool](https://dangerisom.github.io/Isom-Lab/getting-started/)**. This guide covers
only what is specific to Vesicle Co-localization.

---

## Before you start

Your computer needs **conda** (Miniforge, Miniconda, or Anaconda).

> **First time on this computer?** Do the one-time **[Setting up your
> computer](https://dangerisom.github.io/Isom-Lab/setup/)** first, then come back here.
> Vesicle Co-localization's own install notes are in **[INSTALL.md](INSTALL.md)**.

---

## Get it and launch it

**1. Download it** from
   **[github.com/isomlab/vesicle_colocalization_quantifier](https://github.com/isomlab/vesicle_colocalization_quantifier)**.
   It is **public**, so no account or password is needed: **Download ZIP**, **GitHub
   Desktop**, or `git clone`. Step by step: **[Get the
   code](https://dangerisom.github.io/Isom-Lab/getting-started/#public-tools)**.

**2. Open the `launchers` folder inside it and double-click:**

- **Mac:** `Launch Vesicle Colocalization.command`
- **Windows:** `Launch Vesicle Colocalization.bat`

The **first** launch takes a few minutes while it builds a private, isolated conda
environment named `vesicle_coloc` containing Python and everything the app needs. Every
launch after that opens straight away. You don't need to type anything.

New to this? **[Launch
it](https://dangerisom.github.io/Isom-Lab/getting-started/#launch-it)** walks through
what you will see, and **[the first-time
hiccups](https://dangerisom.github.io/Isom-Lab/getting-started/#the-first-time-hiccups)**
covers macOS blocking the file, Windows SmartScreen, and a double-click that does
nothing.

---

## Use it

1. **Load your two channels** — the images to compare.
2. **Dial in the thresholds.** Each channel has its own low / mid / high sliders, plus
   minimum and maximum contour areas to keep noise out and small puncta in.
3. **Run.** The app detects contours in each channel, intersects their masks, and draws
   the overlap regions in yellow on the composite overlay.
4. **Export.** You get the metrics (`total1`, `total2`, `overlap_count`, `frac1`,
   `frac2`) as CSV, the annotated images, and a timestamped log of every parameter used.

Sample images to try it on are in [`examples/`](../examples).

If you'd rather work in a Terminal:

```bash
conda activate vesicle_coloc
vesicle-coloc-gui
```

---

## Updating later

Refresh the folder the way you got it — see **[Updating
later](https://dangerisom.github.io/Isom-Lab/getting-started/#updating-later)**. If a
release changes what the tool depends on, delete its environment and let the launcher
rebuild it on the next double-click:

```bash
conda env remove -n vesicle_coloc
```

---

## If something goes wrong

Most problems are one of a handful of things — start with **[Try these
first](https://dangerisom.github.io/Isom-Lab/getting-started/#try-these-first)**, then
the rest of **[If something goes
wrong](https://dangerisom.github.io/Isom-Lab/getting-started/#if-something-goes-wrong)**.

Stuck? Send Dan (<a href="&#109;&#97;&#105;&#108;&#116;&#111;&#58;&#100;&#105;&#115;&#111;&#109;&#64;&#109;&#105;&#97;&#109;&#105;&#46;&#101;&#100;&#117;">&#100;&#105;&#115;&#111;&#109;<span>&#64;</span>&#109;&#105;&#97;&#109;&#105;<span>&#46;</span>&#101;&#100;&#117;</a>) the exact command you ran and the message you got — the shared page lists **[what to include](https://dangerisom.github.io/Isom-Lab/getting-started/#still-stuck)**.
