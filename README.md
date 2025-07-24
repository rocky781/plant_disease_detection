# Plant Disease Detection using Deep Learning

This is an end-to-end deep learning project for detecting plant diseases from leaf images using CNN (Convolutional Neural Networks) with VGG16 as the base model.

## Project Overview

This project implements a CNN-based image classification system that can detect diseases in plant leaves. The model uses transfer learning with VGG16 pre-trained on ImageNet.

## Features

- **Data Ingestion**: Download and extract image data from Google Drive
- **Base Model Preparation**: Load and customize VGG16 model
- **Model Training**: Train the model with data augmentation
- **Model Evaluation**: Evaluate model performance with MLflow tracking
- **Web Application**: Flask-based web interface for predictions

## Tech Stack

- **Deep Learning**: TensorFlow/Keras
- **Web Framework**: Flask
- **MLOps Tools**: MLflow, DVC
- **Data Processing**: NumPy, Pandas
- **Visualization**: Matplotlib, Seaborn

## Project Structure

```
plant_disease_detection/
├── app.py                    # Flask web application
├── main.py                   # Main training pipeline
├── template.py              # Folder structure generator
├── requirements.txt         # Project dependencies
├── setup.py                # Package setup
├── config/
│   └── config.yaml          # Configuration file
├── params.yaml             # Model parameters
├── templates/
│   └── index.html          # Web interface template
├── src/
│   └── cnnClassifier/
│       ├── components/      # ML components
│       │   ├── data_ingestion.py
│       │   ├── prepare_base_model.py
│       │   ├── model_training.py
│       │   └── model_evaluation_mlflow.py
│       ├── config/         # Configuration manager
│       ├── entity/         # Data classes
│       ├── pipeline/       # Training pipelines
│       └── utils/          # Utility functions
└── model/                  # Trained models
```

## Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd plant_disease_detection
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install the package:
```bash
pip install -e .
```

## Usage

### Run Training Pipeline

```bash
python main.py
```

### Run Web Application

```bash
python app.py
```

Then open http://localhost:5000 in your browser.

### Make Predictions

Upload a leaf image through the web interface to get predictions.

## Model Details

- **Base Model**: VGG16 (pre-trained on ImageNet)
- **Input Size**: 224x224x3
- **Classes**: Disease classes based on dataset
- **Optimizer**: Adam
- **Learning Rate**: 0.001
- **Batch Size**: 16
- **Epochs**: 5

## MLflow Tracking

Model training metrics are tracked using MLflow. Run MLflow UI to view experiments:

```bash
mlflow ui
```

## DVC Pipeline

The project uses DVC for pipeline management. View the pipeline with:

```bash
dvc dag
```

## License

MIT License

## Author

Rakesh_A_RATHINAM_ARTS
