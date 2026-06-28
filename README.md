# AI Air Canvas & Gesture Media Controller

A real-time computer vision desktop application that tracks hand gestures to draw on a virtual canvas and interact directly with the Windows Operating System to control media playback. Built using Google's MediaPipe Tasks API, OpenCV, and PyAutoGUI.

## 🚀 Features
* **Virtual Drawing Canvas:** Draw smooth lines on your live webcam feed using just your index finger.
* **OS-Level Media Control:** Use hand signs to trigger global system shortcuts (Play/Pause, Mute, Next Track) from across the room.
* **Coordinate Smoothing:** Integrated mathematical smoothing to remove webcam tracking noise and stabilize input rendering.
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

## 📦 Installation & Setup

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git)
   cd YOUR_REPOSITORY_NAME