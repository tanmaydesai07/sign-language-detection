import pickle
import cv2
import mediapipe as mp
import numpy as np
from collections import deque, Counter
import time

# Load the trained model
model_dict = pickle.load(open('./model.p', 'rb'))
model = model_dict['model']

# Initialize webcam
cap = cv2.VideoCapture(1)

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

# Use static_image_mode=False for video, higher confidence threshold
hands = mp_hands.Hands(static_image_mode=False, min_detection_confidence=0.5, min_tracking_confidence=0.5)

# Map numeric labels to letters (excluding J and Z) + SPACE and DELETE
labels_dict = {
    0: 'A', 1: 'B', 2: 'C', 3: 'D', 4: 'E', 5: 'F', 6: 'G', 7: 'H', 8: 'I',
    9: 'K', 10: 'L', 11: 'M', 12: 'N', 13: 'O', 14: 'P', 15: 'Q', 16: 'R',
    17: 'S', 18: 'T', 19: 'U', 20: 'V', 21: 'W', 22: 'X', 23: 'Y',
    24: 'SPACE', 25: 'DELETE'
}

# For prediction smoothing - keeps last 5 predictions
prediction_history = deque(maxlen=5)

# For letter capture system
captured_text = ""
last_capture_time = 0
capture_delay = 5.0  # Hold gesture for 5 seconds to capture
current_hold_start = None
current_held_letter = None
blink_effect = False
blink_time = 1.0

while True:
    data_aux = []
    x_ = []
    y_ = []

    ret, frame = cap.read()
    if not ret:
        break

    # Flip frame horizontally for mirror effect (same as training)
    frame = cv2.flip(frame, 1)

    H, W, _ = frame.shape
    current_time = time.time()

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(frame_rgb)

    # Reset hold tracking if no hand detected
    if not results.multi_hand_landmarks:
        current_hold_start = None
        current_held_letter = None

    if results.multi_hand_landmarks:
        # Only process the first hand detected to ensure consistency
        hand_landmarks = results.multi_hand_landmarks[0]

        # Draw hand landmarks
        mp_drawing.draw_landmarks(
            frame,
            hand_landmarks,
            mp_hands.HAND_CONNECTIONS,
            mp_drawing_styles.get_default_hand_landmarks_style(),
            mp_drawing_styles.get_default_hand_connections_style())

        # Extract landmark coordinates
        for i in range(len(hand_landmarks.landmark)):
            x = hand_landmarks.landmark[i].x
            y = hand_landmarks.landmark[i].y
            x_.append(x)
            y_.append(y)

        # Normalize coordinates relative to bounding box
        for i in range(len(hand_landmarks.landmark)):
            x = hand_landmarks.landmark[i].x
            y = hand_landmarks.landmark[i].y
            data_aux.append(x - min(x_))
            data_aux.append(y - min(y_))

        # Get bounding box coordinates
        x1 = int(min(x_) * W) - 10
        y1 = int(min(y_) * H) - 10
        x2 = int(max(x_) * W) - 10
        y2 = int(max(y_) * H) - 10

        # Make prediction with confidence
        prediction = model.predict([np.asarray(data_aux)])
        prediction_proba = model.predict_proba([np.asarray(data_aux)])
        confidence = np.max(prediction_proba) * 100

        predicted_character = labels_dict[int(prediction[0])]

        # Add to history for smoothing
        prediction_history.append(predicted_character)

        # Use most common prediction in recent history (voting)
        if len(prediction_history) >= 3:
            most_common = Counter(prediction_history).most_common(1)[0][0]
            predicted_character = most_common

        # Letter capture logic with hold timer
        if current_held_letter != predicted_character:
            current_held_letter = predicted_character
            current_hold_start = current_time

        # Calculate hold duration
        hold_duration = current_time - current_hold_start if current_hold_start else 0
        hold_progress = min(hold_duration / capture_delay, 1.0)

        # Capture letter after holding for required time
        if hold_duration >= capture_delay and current_time - last_capture_time > 0.5:
            if predicted_character == 'DELETE':
                if len(captured_text) > 0:
                    captured_text = captured_text[:-1]
                    blink_effect = True
                    blink_time = current_time
            elif predicted_character == 'SPACE':
                captured_text += ' '
                blink_effect = True
                blink_time = current_time
            else:
                captured_text += predicted_character
                blink_effect = True
                blink_time = current_time

            last_capture_time = current_time
            current_hold_start = current_time  # Reset to prevent multiple captures

        # Draw bounding box and prediction with confidence
        box_color = (0, 255, 0) if hold_progress < 1.0 else (0, 255, 255)  # Green -> Yellow when ready
        cv2.rectangle(frame, (x1, y1), (x2, y2), box_color, 4)

        # Draw hold progress bar
        bar_width = x2 - x1
        bar_height = 10
        bar_x = x1
        bar_y = y2 + 10
        cv2.rectangle(frame, (bar_x, bar_y), (bar_x + bar_width, bar_y + bar_height), (50, 50, 50), -1)
        cv2.rectangle(frame, (bar_x, bar_y), (bar_x + int(bar_width * hold_progress), bar_y + bar_height), (0, 255, 0), -1)

        cv2.putText(frame, f'{predicted_character} ({confidence:.1f}%)', (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.3, box_color, 3, cv2.LINE_AA)

    # Display captured text with blink effect
    text_y_pos = 80
    if blink_effect and current_time - blink_time < 0.3:
        # White background blink
        cv2.rectangle(frame, (10, text_y_pos - 50), (W - 10, text_y_pos + 10), (255, 255, 255), -1)
        cv2.putText(frame, f'Typed: {captured_text}', (20, text_y_pos),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3, cv2.LINE_AA)
    else:
        blink_effect = False
        cv2.rectangle(frame, (10, text_y_pos - 50), (W - 10, text_y_pos + 10), (0, 0, 0), -1)
        cv2.putText(frame, f'Typed: {captured_text}', (20, text_y_pos),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3, cv2.LINE_AA)

    # Instructions
    cv2.putText(frame, 'Hold gesture for 2 sec to type | Press Q to quit | Press R to reset',
                (10, H - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2, cv2.LINE_AA)

    cv2.imshow('Sign Language Detector', frame)

    # Keyboard controls
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('r'):
        captured_text = ""
        print("Text reset!")

cap.release()
cv2.destroyAllWindows()

# Print final captured text
print(f'\nFinal captured text: "{captured_text}"')

