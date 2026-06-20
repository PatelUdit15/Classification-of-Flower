import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import os

# Model Define kar rahe hain
model = keras.Sequential([
    layers.Input(shape=(128, 128, 3)),
    layers.Conv2D(32, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),
    layers.Conv2D(64, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),
    layers.Conv2D(128, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),
    layers.Flatten(),
    layers.Dropout(0.5),
    layers.Dense(128, activation='relu'),
    layers.Dense(1, activation='softmax')  # For single class (can be extended)
])

# Model Compile
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# Model Save
if not os.path.exists("models"):
    os.makedirs("models")
model.save("models/hibiscus_cnn.keras")

print("✅ Model Design & Save Ho Gaya!")
print("Model architecture:")
model.summary()
