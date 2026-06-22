# Chrome T-Rex Automation Bot

A real-time computer vision script built in Python designed to automate game loops by intercepting hardware display pixel matrices, calculating obstacle density thresholds, and generating simulated system keyboard events.

## 🚀 Automation Mechanics & Implementation
* **Dynamic Screen Box Interception:** Uses Pillow's `ImageGrab` subsystem to target a specific spatial bounding box matrix coordinate array directly ahead of the player asset layer.
* **Grayscale Threshold Analytics:** Converts active multi-channel screen captures into clean single-channel 8-bit grayscale formats (`'L'`). This collapses red, green, and blue attributes to dramatically optimize loop runtime performance speeds.
* **Simulated Hardware Inputs:** Iterates over the coordinate grid vectors to detect obstacle boundaries. If values cross below a specific dark spectrum threshold, it flags a structural trigger routine using `pyautogui` to execute an instantaneous spacebar jump command.

## 🛠️ Software Stack
* **Language Environment:** Python 3.x
* **Core Subsystems:** Pillow Imaging Engine, PyAutoGUI Hardware Simulation Suite
