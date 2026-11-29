# Maya to Unreal Batch Exporter

A lightweight Python and PySide6 pipeline tool for Autodesk Maya 2025 designed to streamline the asset export workflow from Maya to Unreal Engine.

![Demo](images/demo.gif)

## Overview
Exporting 3D assets from Maya to Unreal Engine often involves repetitive manual tasks such as resetting pivots, freezing transformations, renaming files with standard prefixes, and relocating meshes to the world origin. This tool automates the entire preparation and batch FBX export process with a single click—while safely restoring the objects back to their original scene positions afterward.

## Features
* **Auto Naming Convention:** Automatically prepends standard Unreal Engine prefixes (`SM_` for Static Meshes, `SK_` for Skeletal Meshes) to exported files.
* **Non-Destructive World Origin Export:** Temporarily moves each selected mesh's pivot to its bottom-center bounding box and relocates it to `(0, 0, 0)` for clean FBX export, then restores the mesh to its original scene coordinates.
* **Automated Mesh Cleanup:** Optional toggles to delete construction history and freeze transformations prior to export.
* **Batch FBX Export:** Export multiple selected meshes simultaneously into individual `.fbx` files with Unreal-ready FBX preset settings (Smoothing Groups enabled, Cameras/Lights excluded).
* **Custom PySide6 UI:** Clean, artist-friendly interface integrated natively into Maya 2025 with directory browsing and in-view status notifications.

## Requirements
* Autodesk Maya 2025 (Python 3.11 / PySide6)

## Installation & Usage
1. Copy the `Maya_To_Unreal_Exporter` folder into your Maya scripts directory:
   ```text
   Documents/maya/2025/scripts/

---------------------------------------------------------------------------------------------

## How To Use?

1.Open Autodesk Maya 2025 and launch the Script Editor (Python tab).

2.Run the following code to open the tool:

import importlib
from Maya_To_Unreal_Exporter import exporter_ui
importlib.reload(exporter_ui)

exporter_ui.run()