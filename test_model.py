import tensorflow as tf# type: ignore
from tensorflow.keras.preprocessing.image import ImageDataGenerator# type: ignore
import pickle

# Enable eager execution
tf.config.run_functions_eagerly(True)

# Dataset Path
dataset_path = "dataset/"  # Yahan tumhari hibiscus images honi chahiye

# Image Generator (Augmentation)
datagen = ImageDataGenerator(
    rescale=1./255, 
    validation_split=0.2,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True,
    zoom_range=0.2
)

train_generator = datagen.flow_from_directory(
    dataset_path,
    target_size=(128, 128),
    batch_size=4,
    class_mode='categorical',  # Changed to categorical for single class
    subset='training')

val_generator = datagen.flow_from_directory(
    dataset_path,
    target_size=(128, 128),
    batch_size=4,
    class_mode='categorical',
    subset='validation')

# Load Model
model = tf.keras.models.load_model("models/hibiscus_cnn.keras")

# Recompile for categorical classification
model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# Model Train Karo
try:
    history = model.fit(
        train_generator, 
        epochs=10, 
        validation_data=val_generator if val_generator.n > 0 else None
    )
    
    # Save training history
    with open("models/training_history.pkl", "wb") as f:
        pickle.dump(history.history, f)
    
    # Train Hone ke baad Model Save Karo
    model.save("models/hibiscus_trained.keras")
    
    print("✅ Model Training & Testing Done!")
    print(f"Final Training Accuracy: {history.history['accuracy'][-1]:.4f}")
    if 'val_accuracy' in history.history:
        print(f"Final Validation Accuracy: {history.history['val_accuracy'][-1]:.4f}")
        
except Exception as e:
    print(f"❌ Training error: {e}")
    print("Note: Need at least 2 classes for proper binary classification or more diverse dataset.")
