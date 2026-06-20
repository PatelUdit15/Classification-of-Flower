# 🌺 Hibiscus Flower Classification using CNN

A deep learning project that uses Convolutional Neural Networks (CNN) to classify hibiscus flower images using TensorFlow/Keras.

## 📋 Project Overview

This project implements a CNN-based image classifier that can identify hibiscus flowers from images. The model is trained on a dataset of hibiscus flower images and can make predictions with high accuracy.

## 🏗️ Model Architecture

- **Input Layer**: 128x128x3 RGB images
- **Conv2D Layer 1**: 32 filters, 3x3 kernel, ReLU activation
- **MaxPooling2D Layer 1**: 2x2 pool size
- **Conv2D Layer 2**: 64 filters, 3x3 kernel, ReLU activation
- **MaxPooling2D Layer 2**: 2x2 pool size
- **Conv2D Layer 3**: 128 filters, 3x3 kernel, ReLU activation
- **MaxPooling2D Layer 3**: 2x2 pool size
- **Flatten Layer**: Converts 2D features to 1D
- **Dropout Layer**: 50% dropout for regularization
- **Dense Layer 1**: 128 neurons, ReLU activation
- **Output Layer**: 1 neuron (softmax activation)

**Total Parameters**: ~3.3M trainable parameters

## 📁 Project Structure

```
MachineLearningProject/
├── dataset/
│   └── habiscus/           # Hibiscus flower images
├── models/
│   ├── hibiscus_cnn.keras          # Base model architecture
│   ├── hibiscus_trained.keras      # Trained model
│   ├── training_history.pkl        # Training metrics
│   └── training_plots.png          # Training visualization
├── train_model.py          # Creates the CNN model architecture
├── test_model.py           # Trains the model with dataset
├── predict.py              # Makes predictions on new images
├── evaluate_model.py       # Evaluates and visualizes model performance
└── requirements.txt        # Python dependencies
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip (Python package manager)

### Installation

1. Clone the repository or download the project files

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

### Running the Project

#### Step 1: Create the Model Architecture
```bash
python train_model.py
```
This creates the CNN model structure and saves it to `models/hibiscus_cnn.keras`

#### Step 2: Train the Model
```bash
python test_model.py
```
This trains the model using the dataset with data augmentation and saves:
- Trained model: `models/hibiscus_trained.keras`
- Training history: `models/training_history.pkl`

#### Step 3: Make Predictions
```bash
python predict.py
```
This loads the trained model and tests it on the hibiscus images in the dataset.

#### Step 4: Evaluate the Model
```bash
python evaluate_model.py
```
This displays the model architecture, training metrics, and generates visualization plots.

## 📊 Training Details

- **Optimizer**: Adam
- **Loss Function**: Categorical Crossentropy
- **Metrics**: Accuracy
- **Epochs**: 10
- **Batch Size**: 4
- **Data Augmentation**: 
  - Rotation (±20°)
  - Width/Height shift (20%)
  - Horizontal flip
  - Zoom (20%)
- **Train/Validation Split**: 80/20

## 🎯 Results

- **Training Accuracy**: 100%
- **Model Size**: 12.61 MB (trainable parameters)
- **Prediction Speed**: ~100-500ms per image

## 📝 Model Files

- `hibiscus_cnn.keras` - Base model architecture (before training)
- `hibiscus_trained.keras` - Fully trained model (after training)
- `training_history.pkl` - Training metrics (accuracy, loss per epoch)
- `training_plots.png` - Visualization of training progress

## 🔧 Customization

### Using Different Images

Edit `predict.py` and change the `img_path` variable:
```python
img_path = "path/to/your/image.jpg"
```

### Adjusting Training Parameters

Edit `test_model.py` to modify:
- `epochs`: Number of training iterations
- `batch_size`: Number of images per batch
- Data augmentation parameters in `ImageDataGenerator`

### Model Architecture

Edit `train_model.py` to:
- Add/remove layers
- Change filter sizes
- Modify activation functions
- Adjust dropout rate

## 📦 Dependencies

- **TensorFlow** (>=2.20.0): Deep learning framework
- **NumPy** (>=2.1.0): Numerical computing
- **Pillow** (>=11.0.0): Image processing
- **Matplotlib** (>=3.10.0): Data visualization
- **h5py** (>=3.11.0): Model serialization

## 🐛 Troubleshooting

### Model File Not Found
If you get a "model file not found" error, run the scripts in order:
1. `train_model.py` (creates architecture)
2. `test_model.py` (trains model)
3. `predict.py` or `evaluate_model.py` (use trained model)

### Low Training Accuracy
- Increase the number of epochs
- Add more diverse training images
- Adjust learning rate or optimizer

### Memory Issues
- Reduce batch size in `test_model.py`
- Use a smaller input image size (change `target_size`)

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📧 Support

For issues or questions, please open an issue in the repository.

---

**Made with ❤️ using TensorFlow and Keras**
