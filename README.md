# Video Thumbnail & Metadata Editor

A lightweight, cross-platform graphical user interface (GUI) utility written in Python that allows users to easily inject custom thumbnail artwork images directly into MP4 video metadata. 

This repository supports development across Windows x86 and Windows ARM64 architectures, with binaries compiled via PyInstaller.

## Features
* **Simple GUI:** Intuitive layout built entirely with native Python interface components.
* **Streamlined Stream Copy:** Uses FFmpeg stream copying configuration (`-c copy`) to inject imagery instantly without time-consuming or quality-degrading video re-encoding.
* **Portable FFmpeg Architecture:** Includes dynamic path resolution to locate its underlying processing engine seamlessly across execution environments.
* **Open Source:** Released under the GPL 3.0 License.

---

## Technical Specifications & Dependencies

### Prerequisites
To run the raw source code directly, you must have **Python 3.x** installed on your system along with an accessible binary copy of **FFmpeg**.

### FFmpeg Special Considerations
This utility relies entirely on **FFmpeg** to run its underlying command-line processes. 
* **Running from Source Code:** You must download the `ffmpeg.exe` binary and place it directly inside the root folder of the local project directory alongside `video_editor_thumbnails.py`. 
* **Running Standalone Binaries:** The pre-compiled releases have `ffmpeg.exe` embedded entirely inside the standalone executable packaging. No external download or installation is required for the compiled binaries.

### Standard Libraries Used
These packages come pre-installed with Python and require no extra configuration:
* `tkinter` / `ttk` — Handles the structural window layout, text readouts, and button actions.
* `filedialog` / `messagebox` — Powers the native OS file pickers and functional user alert popups.
* `os` / `sys` / `subprocess` — Manages dynamic system path routing and external binary execution.

### Third-Party Dependencies
Unlike standard image manipulation utilities, this specific tool relies on external system binaries rather than Python pip packages.
* **No `pip` packages required.** All primary media parsing operations are offloaded to the native system call array.
