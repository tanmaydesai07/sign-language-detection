"""
Quick Test Script - Verify Your Setup
Run this before the presentation to make sure everything works!
"""

import os
import sys

print("=" * 60)
print("Sign Language Detector - System Check")
print("=" * 60)

# Check Python version
print(f"\n✓ Python version: {sys.version.split()[0]}")

# Check required files
required_files = {
    'data.pickle': 'Dataset file (created by create_dataset.py)',
    'model.p': 'Trained model file (created by train_classifier.py)',
    'inference_classifier_enhanced.py': 'Enhanced inference system',
    'collect_new_gestures.py': 'Script to collect SPACE and DELETE gestures'
}

print("\n" + "=" * 60)
print("Checking Required Files:")
print("=" * 60)

all_files_present = True
for filename, description in required_files.items():
    if os.path.exists(filename):
        print(f"✓ {filename:40} - Found")
    else:
        print(f"✗ {filename:40} - MISSING!")
        print(f"  Description: {description}")
        all_files_present = False

# Check required packages
print("\n" + "=" * 60)
print("Checking Required Packages:")
print("=" * 60)

required_packages = {
    'cv2': 'opencv-python',
    'mediapipe': 'mediapipe',
    'numpy': 'numpy',
    'sklearn': 'scikit-learn',
    'pickle': 'pickle (built-in)'
}

all_packages_present = True
for package_name, pip_name in required_packages.items():
    try:
        if package_name == 'pickle':
            import pickle
        elif package_name == 'cv2':
            import cv2
        elif package_name == 'mediapipe':
            import mediapipe
        elif package_name == 'numpy':
            import numpy
        elif package_name == 'sklearn':
            import sklearn
        print(f"✓ {pip_name:40} - Installed")
    except ImportError:
        print(f"✗ {pip_name:40} - NOT INSTALLED!")
        all_packages_present = False

# Check data directory
print("\n" + "=" * 60)
print("Checking Data Directory:")
print("=" * 60)

if os.path.exists('data'):
    classes = sorted([d for d in os.listdir('data') if os.path.isdir(os.path.join('data', d))])
    print(f"✓ Data directory found with {len(classes)} classes")
    print(f"  Classes: {', '.join(classes)}")

    if len(classes) == 24:
        print("\n  📝 Note: You have 24 classes (letters only)")
        print("  💡 To add SPACE and DELETE, run: python collect_new_gestures.py")
    elif len(classes) == 26:
        print("\n  ✓ You have all 26 classes (including SPACE and DELETE)!")
    else:
        print(f"\n  ⚠ Unexpected number of classes: {len(classes)}")
else:
    print("✗ Data directory not found!")
    all_files_present = False

# Check model contents
print("\n" + "=" * 60)
print("Checking Model:")
print("=" * 60)

if os.path.exists('model.p'):
    try:
        import pickle
        with open('model.p', 'rb') as f:
            model_dict = pickle.load(f)
            if 'model' in model_dict:
                model = model_dict['model']
                print(f"✓ Model loaded successfully")
                print(f"  Model type: {type(model).__name__}")
                if hasattr(model, 'n_classes_'):
                    print(f"  Number of classes: {model.n_classes_}")
            else:
                print("✗ Model file doesn't contain 'model' key")
    except Exception as e:
        print(f"✗ Error loading model: {e}")

# Summary
print("\n" + "=" * 60)
print("Summary:")
print("=" * 60)

if all_files_present and all_packages_present:
    print("✅ All systems ready!")
    print("\nYou can now run:")
    print("  1. python inference_classifier_enhanced.py  (for demo)")
    print("  2. python collect_new_gestures.py          (to add SPACE/DELETE)")
else:
    print("⚠ Some components are missing. Please:")
    if not all_packages_present:
        print("  - Install missing packages: pip install -r requirements.txt")
    if not all_files_present:
        print("  - Run create_dataset.py to create data.pickle")
        print("  - Run train_classifier.py to create model.p")

print("\n" + "=" * 60)
print("Good luck with your presentation! 🍀")
print("=" * 60)

