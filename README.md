# Pixel Pet

A lightweight desktop pixel pet that stays on top of your windows, animates between awake and sleeping states, reacts to mouse activity, and can be dragged or closed from its context menu.

## Features

- Animated awake and sleep states using the included `images/` folder
- Idle detection and wake-up messages
- Drag the pet with the left mouse button
- Right-click to exit
- Runs locally without external services or accounts

## Technologies

- Python 3.10+
- PyQt5
- pynput

## Install and run

1. Create a virtual environment:

   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Start the pet:

   ```powershell
   python pet.py
   ```

The project intentionally includes only the source code and the single `images/` asset folder. Packaged executables, ZIP archives, duplicate pet applications, build output, and personal files are excluded.

![Demo](./images/Awake1.PNG)
