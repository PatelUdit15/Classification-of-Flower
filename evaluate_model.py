import tensorflow as tf # type: ignore
import matplotlib.pyplot as plt # type: ignore
import pickle
import os

# Model Load Karo
model_path = "models/hibiscus_trained.keras"
if not os.path.exists(model_path):
    model_path = "models/hibiscus_cnn.keras"
    print(f"⚠️ Using base model: {model_path}")
else:
    print(f"✅ Using trained model: {model_path}")

model = tf.keras.models.load_model(model_path)

# Model Summary Print Karo
print("\n📋 Model Architecture:")
model.summary()

# Training History Load Karo (Agar available ho)
history_path = "models/training_history.pkl"
if os.path.exists(history_path):
    try:
        with open(history_path, "rb") as f:
            history = pickle.load(f)

        print("\n📊 Training History Found!")
        print(f"Final Training Accuracy: {history['accuracy'][-1]:.4f}")
        if 'val_accuracy' in history:
            print(f"Final Validation Accuracy: {history['val_accuracy'][-1]:.4f}")
        
        # Accuracy & Loss Plot Karo
        plt.figure(figsize=(12, 4))
        
        # Accuracy Plot
        plt.subplot(1, 2, 1)
        plt.plot(history["accuracy"], label="Training Accuracy", marker='o')
        if "val_accuracy" in history:
            plt.plot(history["val_accuracy"], label="Validation Accuracy", marker='s')
        plt.legend()
        plt.title("Model Accuracy")
        plt.xlabel("Epoch")
        plt.ylabel("Accuracy")
        plt.grid(True)
        
        # Loss Plot
        plt.subplot(1, 2, 2)
        plt.plot(history["loss"], label="Training Loss", marker='o')
        if "val_loss" in history:
            plt.plot(history["val_loss"], label="Validation Loss", marker='s')
        plt.legend()
        plt.title("Model Loss")
        plt.xlabel("Epoch")
        plt.ylabel("Loss")
        plt.grid(True)

        plt.tight_layout()
        plt.savefig("models/training_plots.png")
        print("✅ Training plots saved to: models/training_plots.png")
        plt.show()

    except Exception as e:
        print(f"❌ Error loading training history: {e}")
else:
    print("\n⚠️ Training history not found! Model summary displayed only.")
