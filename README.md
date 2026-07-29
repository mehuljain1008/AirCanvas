# AI Air Canvas & Gesture Media Controller

A real-time computer vision desktop application that tracks hand gestures to draw on a virtual canvas and interact directly with the Windows Operating System to control media playback. Built using Google's MediaPipe Tasks API, OpenCV, and PyAutoGUI.

## 🚀 Features
* **Virtual Drawing Canvas:** Draw smooth lines on your live webcam feed using just your index finger.
* **Gesture Color Picker:** Hover over an on-screen palette to switch draw colors or select an eraser — no keyboard needed.
* **OS-Level Media Control:** Use hand signs to trigger global system shortcuts (Play/Pause, Mute, Next Track) from across the room.
* **Coordinate Smoothing:** Integrated mathematical smoothing to remove webcam tracking noise and stabilize input rendering.
* **Standalone Deployment:** Compiled into a lightweight `.exe` using PyInstaller for execution on machines without a Python environment.

## 🖐️ Gesture Reference
| Hand Gesture | Detected State | Action Triggered |
| :--- | :--- | :--- |
| **Index Finger Up** | Index Only | Draw on Canvas |
| **Peace Sign** | Index & Middle Up | Hover Cursor / Select Color from Palette |
| **Open Palm** | All Fingers Up | Clear Canvas |
| **Tight Fist** | All Fingers Down | Play / Pause Media |
| **Pinky Only** | Pinky Up | Next Track (Skip) |
| **Three Fingers** | Index, Middle, Ring | Toggle System Mute |

## 🎨 Color Picker
A palette bar sits along the top of the window with five colors plus an eraser. Hold the peace-sign gesture over a swatch for about half a second to select it — a progress bar fills in under the swatch as you hover, and the active color is highlighted with a white border.

## 🛠️ Tech Stack
* **Language:** Python
* **Computer Vision:** OpenCV (`opencv-python`)
* **Machine Learning Engine:** Google MediaPipe (Hand Landmarker Tasks API, running in VIDEO mode for smooth frame-to-frame tracking)
* **OS Integration:** PyAutoGUI

## 📦 Installation & Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
   cd YOUR_REPOSITORY_NAME
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:
   ```bash
   python air_canvas.py
   ```
   The first run will automatically download the MediaPipe hand-landmarker model if it isn't already present.

## ▶️ Usage
* Point your webcam at yourself with enough room to raise your hand.
* Raise your **index finger** to draw.
* Hold a **peace sign** over the palette to switch colors or select the eraser.
* Use the other gestures listed above to clear the canvas or control media playback.
* Press `q` with the app window focused to quit.

## 📁 Project Structure
```
AirCanvas/
├── air_canvas.py         # Main application
├── hand_landmarker.task  # MediaPipe hand-tracking model (auto-downloaded if missing)
├── launch_gestures.bat   # Windows launcher script
├── requirements.txt      # Python dependencies
└── README.md
```

## 🔧 Known Limitations
* Palette swatch positions assume a reasonably wide webcam frame; on narrow resolutions the rightmost swatches may sit near the edge of the window.
* Gesture detection accuracy depends on lighting and camera quality.

## 📄 License
Feel free to specify a license here (e.g. MIT) if you plan to open-source this.
