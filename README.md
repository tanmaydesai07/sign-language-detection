# Sign Language Alphabet Detector

A real-time sign language alphabet detector using computer vision and machine learning.

## Features
- Detects 24 static ASL alphabet signs (A-I, K-Y) - excludes J and Z as they require motion
- Uses MediaPipe for hand landmark detection
- Random Forest classifier for sign recognition
- Real-time inference with webcam
- Mirrored webcam display for intuitive hand positioning

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Step 1: Collect Training Data
Run the data collection script to capture images for each sign:
```bash
python collect_imgs.py
```
- The script will loop through all 24 classes (0-23)
- For each class, position your hand in the corresponding sign
- Press 'Q' when ready to start capturing
- 100 images will be automatically captured for each class
- The webcam is mirrored for easier positioning

**Sign mapping:**
- 0-8: A, B, C, D, E, F, G, H, I
- 9-17: K, L, M, N, O, P, Q, R, S
- 18-23: T, U, V, W, X, Y

### Step 2: Create Dataset
Extract hand landmarks from the collected images:
```bash
python create_dataset.py
```
This creates a `data.pickle` file containing the hand landmark features.

### Step 3: Train the Model
Train the Random Forest classifier:
```bash
python train_classifier.py
```
This creates a `model.p` file with the trained model and shows the accuracy score.

### Step 4: Run Real-time Detection
Run the inference script to detect signs in real-time:
```bash
python inference_classifier.py
```
- Position your hand in front of the webcam
- The detected letter will appear above your hand
- Press 'Q' to quit

## Project Structure
```
sign-language/
├── collect_imgs.py          # Collect training images
├── create_dataset.py         # Extract hand landmarks
├── train_classifier.py       # Train the classifier
├── inference_classifier.py   # Real-time detection
├── requirements.txt          # Dependencies
├── data/                     # Training images (0-23 folders)
├── data.pickle              # Extracted features (generated)
└── model.p                  # Trained model (generated)
```

## Notes
- J and Z require dynamic motion and are not included in this static sign detector
- For best results, use good lighting and a plain background
- The webcam is mirrored (flipped horizontally) for a natural mirror-like experience

