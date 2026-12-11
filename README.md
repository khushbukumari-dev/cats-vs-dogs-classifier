# Cats vs Dogs Image Classifier using CNN

## Project Overview
This project uses a Convolutional Neural Network (CNN) to classify images into two categories: Cats and Dogs.

The model was developed using TensorFlow and Keras, and a web application was created using Streamlit to allow users to upload images and view predictions.

## Features
- Cat and Dog image classification.
- Image upload through a Streamlit web interface.
- Image preprocessing and normalization.
- Prediction with probability scores.
- CNN architecture experimentation and model comparison.

## Technologies Used
- Python
- TensorFlow and Keras
- NumPy
- Matplotlib
- Scikit-learn
- Pillow
- Streamlit
- Jupyter Notebook

## Model Development
The project includes two CNN experiments:

1. Baseline CNN
2. Improved CNN with data augmentation, Global Average Pooling and Dropout.

The Baseline CNN achieved **81.06% validation accuracy**, while the Improved CNN achieved **78.24% validation accuracy**.

The Baseline CNN was selected as the final model based on validation performance.

## Dataset
The project uses the Microsoft Cats vs Dogs image dataset.

The dataset is not included in this repository because of its large size. Download and extract the dataset separately before running the training notebook.

## Project Structure
```text
cats-vs-dogs-classifier/
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── notebooks/
├── src/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/khushbukumari-dev/cats-vs-dogs-classifier.git
cd cats-vs-dogs-classifier
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

The trained model file is not included in this repository. Place the trained model at:

```text
models/cats_vs_dogs_final.keras
```

Then run:

```bash
streamlit run app.py
```

## Limitations
- The current model is trained only for Cat and Dog classification.
- It may classify unrelated images into one of these two classes.
- Predictions on images outside the training categories are not reliable.

## Future Improvements
- Add an Other/Neither category.
- Improve classification performance.
- Experiment with additional CNN architectures.
- Deploy the application online.

## Author
Khushbu Kumari

B.Tech CSE (AI & ML)