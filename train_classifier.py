import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np


data_dict = pickle.load(open('./data.pickle', 'rb'))

data = data_dict['data']
labels = data_dict['labels']

# Check for consistent data lengths
data_lengths = [len(d) for d in data]
print(f'Data length range: {min(data_lengths)} to {max(data_lengths)}')

# Filter to keep only data with the most common length (42 features for 21 landmarks)
from collections import Counter
most_common_length = Counter(data_lengths).most_common(1)[0][0]
print(f'Most common data length: {most_common_length}')

# Filter data to keep only consistent length samples
filtered_data = []
filtered_labels = []
for i, sample in enumerate(data):
    if len(sample) == most_common_length:
        filtered_data.append(sample)
        filtered_labels.append(labels[i])

print(f'Filtered: {len(filtered_data)} samples kept out of {len(data)} (removed {len(data) - len(filtered_data)} inconsistent samples)')

data = np.asarray(filtered_data)
labels = np.asarray(filtered_labels)

x_train, x_test, y_train, y_test = train_test_split(data, labels, test_size=0.2, shuffle=True, stratify=labels)

model = RandomForestClassifier()

model.fit(x_train, y_train)

y_predict = model.predict(x_test)

score = accuracy_score(y_predict, y_test)

print('{}% of samples were classified correctly !'.format(score * 100))

f = open('model.p', 'wb')
pickle.dump({'model': model}, f)
f.close()
