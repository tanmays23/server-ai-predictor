import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Example training data
# [CPU, Memory, Disk, Network]
X = np.array([
    [20,30,40,20],
    [80,85,90,70],
    [60,65,70,60],
    [10,20,15,10],
    [90,95,92,85],
    [50,55,50,45],
    [30,35,40,30],
    [70,75,80,65]
])

# Failure probability labels (0 = safe, 1 = failure)
y = np.array([
    [0],
    [1],
    [1],
    [0],
    [1],
    [0],
    [0],
    [1]
])

# Build model
model = Sequential()
model.add(Dense(8, input_dim=4, activation='relu'))
model.add(Dense(4, activation='relu'))
model.add(Dense(1, activation='sigmoid'))

# Compile model
model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])

# Train model
model.fit(X, y, epochs=100, verbose=1)

# Save model
model.save("model.h5")

print("Model saved as model.h5")