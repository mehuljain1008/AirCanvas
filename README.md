# AI Air Canvas & Gesture Media Controller

A real-time computer vision desktop application that tracks hand gestures to draw on a virtual canvas and interact directly with the Windows Operating System to control media playback. Built using Google's MediaPipe Tasks API, OpenCV, and PyAutoGUI.

## 🚀 Features
* **Virtual Drawing Canvas:** Draw smooth lines on your live webcam feed using just your index finger.
* **OS-Level Media Control:** Use hand signs to trigger global system shortcuts (Play/Pause, Mute, Next Track) from across the room.
* **Coordinate Smoothing:** Integrated mathematical smoothing (exponential moving average) to remove webcam tracking noise and stabilize input rendering.
* **Standalone Deployment:** Compiled into a lightweight `.exe` using PyInstaller for execution on machines without a Python environment.

## 🖐️ Gesture Reference
| Hand Gesture | Detected State | System Action Triggered |
| :--- | :--- | :--- |
| **Index Finger Up** | Index Only | Draw on Canvas |
| **Peace Sign** | Index & Middle Up | Hover Cursor (No Drawing) |
| **Open Palm** | All Fingers Up | Clear Canvas |
| **Tight Fist** | All Fingers Down | Play / Pause Media |
| **Pinky Only** | Pinky Up | Next Track (Skip) |
| **Three Fingers** | Index, Middle, Ring | Toggle System Mute |

## 🛠️ Tech Stack
* **Language:** Python
* **Computer Vision:** OpenCV (`opencv-python`)
* **Machine Learning Engine:** Google MediaPipe (Hand Landmarker Tasks API)
* **OS Integration:** PyAutoGUI

## ⚙️ How It Works

1. The webcam feed (or a phone camera streamed over the local network) is captured frame-by-frame using OpenCV.
2. Each frame is passed to MediaPipe's Hand Landmarker model, which returns 21 key landmark points on the detected hand.
3. By comparing the y-coordinates of fingertip landmarks against their corresponding knuckle landmarks, the app determines which fingers are extended.
4. Specific finger combinations map to specific actions — drawing, clearing the canvas, or sending simulated key presses to control system media.
5. A cooldown timer prevents a single held gesture from repeatedly firing the same action, and coordinate smoothing reduces jitter for cleaner drawing.

## 📦 Installation & Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/mehuljain1008/AirCanvas.git
   cd AirCanvas
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # macOS/Linux
   ```

3. Install the required dependencies:
   ```bash
   pip install opencv-python mediapipe pyautogui numpy
   ```

4. Run the application:
   ```bash
   python air_canvas.py
   ```

   On Windows, you can also double-click `launch_gestures.bat` to activate the environment and launch the app directly.

   > **Note:** The app expects a camera feed URL (e.g., from an IP camera app on your phone) or your default webcam — update the `cv2.VideoCapture(...)` line in `air_canvas.py` with your own camera source before running.

5. Press `q` at any time to quit the application.

## 📄 Project Files
| File | Purpose |
| :--- | :--- |
| `air_canvas.py` | Main application logic |
| `hand_landmarker.task` | Pre-trained MediaPipe hand detection model |
| `launch_gestures.bat` | Windows shortcut to launch the app without a terminal |
| `air_canvas.spec` | PyInstaller configuration for building a standalone `.exe` |

## 🔮 Future Scope
This is an active prototype. Planned directions include expanding gesture-based control to smart home devices, exploring accessibility applications for users with limited mobility, and adding support for multi-hand and custom gesture training.

## 👤 Author
Mehul Jain — B.Tech (AI/ML), Teerthanker Mahaveer University
[GitHub](https://github.com/mehuljain1008) · [Project Repo](https://github.com/mehuljain1008/AirCanvas)
