import os
import cv2

DATA_DIR = './data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Add only 2 new classes: 24 (SPACE) and 25 (DELETE)
new_classes = [24, 25]
gesture_names = {24: 'SPACE', 25: 'DELETE'}
dataset_size = 100

# Try 0 first, if it doesn't work, change to 1 or 2
cap = cv2.VideoCapture(1)

for j in new_classes:
    if not os.path.exists(os.path.join(DATA_DIR, str(j))):
        os.makedirs(os.path.join(DATA_DIR, str(j)))

    print(f'Collecting data for class {j} ({gesture_names[j]})')
    print(f'Suggested gesture for {gesture_names[j]}:')
    if j == 24:
        print('  - SPACE: Open palm facing camera (all fingers extended)')
    else:
        print('  - DELETE: Closed fist')

    done = False
    while True:
        ret, frame = cap.read()
        frame = cv2.flip(frame, 1)  # Flip horizontally for mirror effect
        cv2.putText(frame, f'Ready for {gesture_names[j]}? Press "Q"!', (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 3, cv2.LINE_AA)
        cv2.imshow('frame', frame)
        if cv2.waitKey(25) == ord('q'):
            break

    counter = 0
    while counter < dataset_size:
        ret, frame = cap.read()
        frame = cv2.flip(frame, 1)  # Flip horizontally for mirror effect
        cv2.putText(frame, f'Collecting {gesture_names[j]}: {counter}/{dataset_size}',
                    (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 3, cv2.LINE_AA)
        cv2.imshow('frame', frame)
        cv2.waitKey(25)
        cv2.imwrite(os.path.join(DATA_DIR, str(j), '{}.jpg'.format(counter)), frame)

        counter += 1

    print(f'Completed collecting {gesture_names[j]} gesture!')

cap.release()
cv2.destroyAllWindows()

print('\nAll gestures collected! Now run create_dataset.py to update data.pickle')

