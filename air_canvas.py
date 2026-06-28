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
options = vision.HandLandmarkerOptions(base_options=base_options, num_hands=1)
detector = vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)

# --- Variables ---
canvas = None
px, py, p_loc_x, p_loc_y = 0, 0, 0, 0
draw_color = (255, 0, 255)
smoothening = 5

# --- NEW: System Control Variables ---
last_action_time = 0
cooldown = 1.5           # Wait 1.5 seconds before allowing another command
display_text = ""
text_timer = 0           # Keeps the notification on screen for a second

while True:
    success, img = cap.read()
    if not success: continue
    
    img = cv2.flip(img, 1)
    if canvas is None: canvas = np.zeros_like(img)

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_img)
    detection_result = detector.detect(mp_image)
    
    current_time = time.time()
    
    if detection_result.hand_landmarks:
        for hand_landmarks in detection_result.hand_landmarks:
            h, w, c = img.shape
            
            # Get all finger states
            index_is_up = hand_landmarks[8].y < hand_landmarks[6].y
            middle_is_up = hand_landmarks[12].y < hand_landmarks[10].y
            ring_is_up = hand_landmarks[16].y < hand_landmarks[14].y
            pinky_is_up = hand_landmarks[20].y < hand_landmarks[18].y
            
            # --- NEW: SYSTEM CONTROLS ---
            
            # Action 1: Fist (All fingers down) -> Play/Pause Media
            if not index_is_up and not middle_is_up and not ring_is_up and not pinky_is_up:
                px, py = 0, 0 # Break drawing line
                if current_time - last_action_time > cooldown:
                    pyautogui.press('playpause')
                    display_text = "SYSTEM: PLAY / PAUSE"
                    text_timer = current_time
                    last_action_time = current_time
                    
            # Action 2: Pinky Only (Like drinking tea) -> Next Track
            elif not index_is_up and not middle_is_up and not ring_is_up and pinky_is_up:
                px, py = 0, 0
                if current_time - last_action_time > cooldown:
                    pyautogui.press('nexttrack')
                    display_text = "SYSTEM: NEXT TRACK"
                    text_timer = current_time
                    last_action_time = current_time
                    
            # Action 3: Three Fingers (Index, Middle, Ring) -> Mute/Unmute
            elif index_is_up and middle_is_up and ring_is_up and not pinky_is_up:
                px, py = 0, 0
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
                px, py = 0, 0
                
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
                cv2.line(canvas, (px, py), (cx, cy), draw_color, 12)
                px, py = cx, cy 
            
            # Peace Sign -> Hover
            elif index_is_up and middle_is_up and not ring_is_up and not pinky_is_up:
                px, py = 0, 0 
                raw_cx, raw_cy = int(hand_landmarks[8].x * w), int(hand_landmarks[8].y * h)
                cv2.circle(img, (raw_cx, raw_cy), 10, (150, 150, 150), cv2.FILLED) 
    else:
        px, py, p_loc_x, p_loc_y = 0, 0, 0, 0 

    # --- UI Overlays ---
    img = cv2.addWeighted(img, 1, canvas, 1, 0)
    
    # Display the system action text for 1.5 seconds so you can read it
    if current_time - text_timer < 1.5:
        cv2.putText(img, display_text, (50, 80), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)
    
    cv2.imshow("Custom Air Canvas", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()