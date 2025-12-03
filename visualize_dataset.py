import pickle
import matplotlib.pyplot as plt
import numpy as np
import os
import cv2
from collections import Counter

# Load the pickle file
data_dict = pickle.load(open('./data.pickle', 'rb'))

data = data_dict['data']
labels = data_dict['labels']

print(f'Total samples in dataset: {len(data)}')
print(f'Total labels: {len(labels)}')

# Show label distribution
label_counts = Counter(labels)
print(f'\nSamples per class:')
for label in sorted(label_counts.keys(), key=lambda x: int(x)):
    print(f'  Class {label}: {label_counts[label]} samples')

# Check data shapes
data_lengths = [len(d) for d in data]
print(f'\nData feature lengths: min={min(data_lengths)}, max={max(data_lengths)}')
print(f'Most common length: {Counter(data_lengths).most_common(1)[0]}')

# Visualize hand landmarks for a few random samples
print('\nVisualizing 6 random samples...')

# Get 6 random samples from different classes
unique_labels = list(set(labels))[:6]  # Get first 6 classes
sample_indices = []

for label in unique_labels:
    # Find first occurrence of this label
    idx = labels.index(label)
    sample_indices.append(idx)

# Also show some original images with their landmarks
DATA_DIR = './data'

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
fig.suptitle('Sample Hand Landmarks from Dataset', fontsize=16)

for idx, ax in enumerate(axes.flat):
    if idx >= len(sample_indices):
        break

    sample_idx = sample_indices[idx]
    label = labels[sample_idx]
    features = data[sample_idx]

    # Reconstruct x, y coordinates from features (features are normalized)
    # We have 42 features: 21 x coordinates + 21 y coordinates (normalized)
    num_landmarks = len(features) // 2
    x_coords = features[::2]  # Every even index
    y_coords = features[1::2]  # Every odd index

    # Plot the hand landmarks
    ax.scatter(x_coords, y_coords, c='red', s=50, zorder=2)
    ax.plot(x_coords, y_coords, 'b-', alpha=0.3, zorder=1)
    ax.set_title(f'Class {label} (Sample {sample_idx})')
    ax.set_xlabel('X coordinate (normalized)')
    ax.set_ylabel('Y coordinate (normalized)')
    ax.invert_yaxis()  # Invert Y axis to match image coordinates
    ax.grid(True, alpha=0.3)
    ax.set_aspect('equal')

plt.tight_layout()
plt.show()

# Show actual images with landmarks drawn
print('\nShowing original images...')

fig2, axes2 = plt.subplots(2, 3, figsize=(15, 10))
fig2.suptitle('Original Images from Dataset', fontsize=16)

for idx, ax in enumerate(axes2.flat):
    if idx >= len(unique_labels):
        break

    label = unique_labels[idx]

    # Get first image from this class
    img_dir = os.path.join(DATA_DIR, str(label))
    if os.path.exists(img_dir):
        img_files = os.listdir(img_dir)
        if img_files:
            img_path = os.path.join(img_dir, img_files[0])
            img = cv2.imread(img_path)
            if img is not None:
                img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                ax.imshow(img_rgb)
                ax.set_title(f'Class {label}')
                ax.axis('off')

plt.tight_layout()
plt.show()

print('\nVisualization complete!')

