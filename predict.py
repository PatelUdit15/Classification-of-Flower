import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

# Load Trained Model
model_path = "models/hibiscus_trained.keras"
if not os.path.exists(model_path):
    model_path = "models/hibiscus_cnn.keras"
    print(f"⚠️ Using base model: {model_path}")
else:
    print(f"✅ Using trained model: {model_path}")

model = tf.keras.models.load_model(model_path)

# Test with one of the dataset images
img_path = "dataset/habiscus/IMG-20250329-WA0006.jpg"  # Using existing image

if not os.path.exists(img_path):
    print(f"❌ Image not found: {img_path}")
    print("Please provide a valid image path.")
else:
    # Load and preprocess image
    img = image.load_img(img_path, target_size=(128, 128))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0  # Normalize
    
    print(f"🔍 Testing image: {img_path}")
    
    # Prediction
    prediction = model.predict(img_array, verbose=0)
    confidence = prediction[0][0]
    
    print(f"📊 Prediction confidence: {confidence:.4f}")
    
    if confidence > 0.5:
        print("🌺 Hibiscus Flower Detected!")
    else:
        print("❌ Not a Hibiscus Flower.")
    
    # Test all images in the dataset
    print("\n📁 Testing all images in dataset:")
    dataset_folder = "dataset/habiscus/"
    for img_file in os.listdir(dataset_folder):
        if img_file.endswith(('.jpg', '.jpeg', '.png')):
            test_path = os.path.join(dataset_folder, img_file)
            img = image.load_img(test_path, target_size=(128, 128))
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0) / 255.0
            
            pred = model.predict(img_array, verbose=0)[0][0]
            result = "🌺 Hibiscus" if pred > 0.5 else "❌ Not Hibiscus"
            print(f"  {img_file}: {result} (confidence: {pred:.4f})")
