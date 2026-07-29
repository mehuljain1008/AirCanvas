import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import os
import pyautogui  # NEW: The system controller
import time       # NEW: For the cooldown timer
 
# 1. Download model
model_path = "hand_landmarker.task"
if not os.path.exists(model_path):
    print("Downloading model...")
    import urllib.request
    urllib.request.urlretrieve("https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task", model_path)
 
# 2. Setup MediaPipe
base_options = python.BaseOptions(model_asset_path=model_path)
options = vision.HandLandmarkerOptions(
    base_options=base_options, 
    num_hands=1,
    running_mode=vision.RunningMode.VIDEO,
    min_hand_detection_confidence=0.6,
    min_tracking_confidence=0.6,
 
)
 
detector = vision.HandLandmarker.create_from_options(options)
 
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("ERROR: Could not open webcam. Check that it's connected and not in use by another app.")
    raise SystemExit(1)
 
# --- Variables ---
canvas = None
px, py, p_loc_x, p_loc_y = 0, 0, 0, 0
draw_color = (128, 0, 128)
brush_thickness = 12
eraser_thickness = 40
smoothening = 5
failed_reads = 0
max_failed_reads = 30
frame_timestamp_ms = 0
 
# --- Color Palette ---
# Each swatch: display name, BGR color (None = eraser), x-range on screen
palette = [
    {"name": "Purple", "color": (128, 0, 128),   "x1": 20,  "x2": 130},
    {"name": "Red",    "color": (0, 0, 139),     "x1": 150, "x2": 260},
    {"name": "Green",  "color": (0, 128, 0),     "x1": 280, "x2": 390},
    {"name": "Blue",   "color": (139, 0, 0),     "x1": 410, "x2": 520},
    {"name": "Yellow", "color": (0, 190, 190),   "x1": 540, "x2": 650},
    {"name": "Eraser", "color": None,            "x1": 670, "x2": 780},
]
palette_y1, palette_y2 = 10, 90
selected_index = 0  # index into palette that's currently active (Purple by default)
hover_start_time = 0
hover_target_index = -1
hover_select_delay = 0.5  # seconds to hover before a swatch is selected
 
# --- NEW: System Control Variables ---
last_action_time = 0
cooldown = 1.5           # Wait 1.5 seconds before allowing another command
display_text = ""
text_timer = 0           # Keeps the notification on screen for a second
 
while True:
    success, img = cap.read()
    if not success: 
        failed_reads += 1
        print(f"Warning: failed to read frame ({failed_reads}/{max_failed_reads})")
        if failed_reads >= max_failed_reads:
            print("ERROR: Webcam stopped responding. Exiting.")
            break
        continue
    failed_reads = 0
    
    img = cv2.flip(img, 1)
    if canvas is None: canvas = np.zeros_like(img)
 
    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_img)
    frame_timestamp_ms += 33  # advance ~30fps worth of time per frame
    detection_result = detector.detect_for_video(mp_image, frame_timestamp_ms)
    
    current_time = time.time()
    
    if detection_result.hand_landmarks:
        for hand_landmarks in detection_result.hand_landmarks:
            h, w, c = img.shape
            
            # Get all finger states
            index_is_up = hand_landmarks[8].y < hand_landmarks[6].y
            middle_is_up = hand_landmarks[12].y < hand_landmarks[10].y
            ring_is_up = hand_landmarks[16].y < hand_landmarks[14].y
            pinky_is_up = hand_landmarks[20].y < hand_landmarks[18].y
            
            
            # Action 1: Fist (All fingers down) -> Play/Pause Media
            if not index_is_up and not middle_is_up and not ring_is_up and not pinky_is_up:
                px, py, p_loc_x, p_loc_y = 0, 0, 0, 0 # Break drawing line
                if current_time - last_action_time > cooldown:
                    pyautogui.press('playpause')
                    display_text = "SYSTEM: PLAY / PAUSE"
                    text_timer = current_time
                    last_action_time = current_time
                    
            # Action 2: Pinky Only (Like drinking tea) -> Next Track
            elif not index_is_up and not middle_is_up and not ring_is_up and pinky_is_up:
                px, py, p_loc_x, p_loc_y = 0, 0, 0, 0
                if current_time - last_action_time > cooldown:
                    pyautogui.press('nexttrack')
                    display_text = "SYSTEM: NEXT TRACK"
                    text_timer = current_time
                    last_action_time = current_time
                    
            # Action 3: Three Fingers (Index, Middle, Ring) -> Mute/Unmute
            elif index_is_up and middle_is_up and ring_is_up and not pinky_is_up:
                px, py, p_loc_x, p_loc_y = 0, 0, 0, 0
                if current_time - last_action_time > cooldown:
                    pyautogui.press('volumemute')
                    display_text = "SYSTEM: MUTED"
                    text_timer = current_time
                    last_action_time = current_time
 
            # --- ORIGINAL DRAWING LOGIC ---
            
            # Open Palm -> Clear
            elif index_is_up and middle_is_up and pinky_is_up and ring_is_up:
                canvas = np.zeros_like(img)
                display_text = "CANVAS CLEARED"
                text_timer = current_time
                px, py, p_loc_x, p_loc_y = 0, 0, 0, 0
                
            # Index Finger Only -> Draw
            elif index_is_up and not middle_is_up and not ring_is_up and not pinky_is_up:
                raw_cx, raw_cy = int(hand_landmarks[8].x * w), int(hand_landmarks[8].y * h)
                
                if p_loc_x == 0 and p_loc_y == 0:
                    p_loc_x, p_loc_y = raw_cx, raw_cy
                    
                smooth_cx = p_loc_x + (raw_cx - p_loc_x) / smoothening
                smooth_cy = p_loc_y + (raw_cy - p_loc_y) / smoothening
                cx, cy = int(smooth_cx), int(smooth_cy)
                p_loc_x, p_loc_y = smooth_cx, smooth_cy
                
                cv2.circle(img, (cx, cy), 15, draw_color, cv2.FILLED)
                if px == 0 and py == 0: px, py = cx, cy
                dist = ((cx - px) ** 2 + (cy - py) ** 2) ** 0.5
                if dist > 40:
                    steps = int(dist // 20)
                    for i in range(1, steps + 1):
                        ix = int(px + (cx - px) * i / steps)
                        iy = int(py + (cy - py) * i / steps)
                        cv2.line(canvas, (px, py), (ix, iy), draw_color, brush_thickness)
                        px, py = ix, iy
                else:
                    cv2.line(canvas, (px, py), (cx, cy), draw_color, brush_thickness)
                px, py = cx, cy 
            
            # Peace Sign -> Hover / Color & Eraser Selection
            elif index_is_up and middle_is_up and not ring_is_up and not pinky_is_up:
                px, py = 0, 0 
                raw_cx, raw_cy = int(hand_landmarks[8].x * w), int(hand_landmarks[8].y * h)
                cv2.circle(img, (raw_cx, raw_cy), 10, (150, 150, 150), cv2.FILLED)
 
                # Check if the fingertip is hovering over a palette swatch
                if palette_y1 <= raw_cy <= palette_y2:
                    hit_index = -1
                    for idx, swatch in enumerate(palette):
                        if swatch["x1"] <= raw_cx <= swatch["x2"]:
                            hit_index = idx
                            break
 
                    if hit_index != -1:
                        if hit_index != hover_target_index:
                            # Started hovering a new swatch, restart the dwell timer
                            hover_target_index = hit_index
                            hover_start_time = current_time
                        elif current_time - hover_start_time > hover_select_delay:
                            # Held long enough -> select it
                            selected_index = hit_index
                            if palette[selected_index]["color"] is None:
                                draw_color = (0, 0, 0)
                                brush_thickness = eraser_thickness
                                display_text = "SELECTED: ERASER"
                            else:
                                draw_color = palette[selected_index]["color"]
                                brush_thickness = 12
                                display_text = f"SELECTED: {palette[selected_index]['name'].upper()}"
                            text_timer = current_time
                    else:
                        hover_target_index = -1
                else:
                    hover_target_index = -1
    else:
        px, py, p_loc_x, p_loc_y = 0, 0, 0, 0 
 
    # --- UI Overlays ---
    img = cv2.addWeighted(img, 1, canvas, 1, 0)
 
    # Draw the color palette bar
    for idx, swatch in enumerate(palette):
        color = swatch["color"] if swatch["color"] is not None else (40, 40, 40)
        cv2.rectangle(img, (swatch["x1"], palette_y1), (swatch["x2"], palette_y2), color, cv2.FILLED)
        if swatch["color"] is None:
            # Label the eraser swatch since it has no color to show
            cv2.putText(img, "ERASE", (swatch["x1"] + 8, palette_y2 - 18),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        # Highlight the currently selected swatch with a white border
        border_color = (255, 255, 255) if idx == selected_index else (100, 100, 100)
        border_thickness = 3 if idx == selected_index else 1
        cv2.rectangle(img, (swatch["x1"], palette_y1), (swatch["x2"], palette_y2), border_color, border_thickness)
        # Show a hover-progress underline while dwelling on a swatch to select it
        if idx == hover_target_index and hover_target_index != selected_index:
            progress = min((current_time - hover_start_time) / hover_select_delay, 1.0)
            fill_width = int((swatch["x2"] - swatch["x1"]) * progress)
            cv2.rectangle(img, (swatch["x1"], palette_y2 - 4), (swatch["x1"] + fill_width, palette_y2), (255, 255, 255), cv2.FILLED)
    
    # Display the system action text for 1.5 seconds so you can read it
    if current_time - text_timer < 1.5:
        cv2.putText(img, display_text, (50, 110), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)
 
    cv2.imshow("Custom Air Canvas", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
 
cap.release()
cv2.destroyAllWindows()
detector.close()
 