
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import os

# Page configuration
st.set_page_config(
    page_title="Cats vs Dogs Classifier",
    page_icon="🐱",
    layout="centered"
)

# Image size
IMG_SIZE = 150

# Model path
MODEL_PATH = "models/cats_vs_dogs_final.keras"

# Load model
@st.cache_resource
def load_model():
    return tf.keras.models.load_model(MODEL_PATH)

model = load_model()

# App heading
st.title("🐱 Cats vs Dogs Classifier 🐶")

st.write(
    "Upload an image and our CNN model will predict "
    "whether it is a Cat or a Dog."
)

st.divider()

# Upload image
uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)
st.info(
    "Note: This model is trained only for Cat and Dog "
    "classification. Predictions for other images may be incorrect."
)

if uploaded_file is not None:

    # Read image
    image = Image.open(uploaded_file).convert("RGB")

    # Display image
    st.image(image, caption="Uploaded Image", width=300)

    # Preprocess image
    image = image.resize((IMG_SIZE, IMG_SIZE))

    image_array = np.array(image, dtype=np.float32)
    image_array = image_array / 255.0

    image_array = np.expand_dims(image_array, axis=0)

    # Prediction
    if st.button("Predict"):

        prediction = model.predict(image_array, verbose=0)[0][0]

        st.subheader("Prediction Result")

        if prediction >= 0.5:
            st.success("🐶 This image is predicted as a DOG!")
            st.write(f"Dog probability: {prediction * 100:.2f}%")

        else:
            st.success("🐱 This image is predicted as a CAT!")
            st.write(f"Cat probability: {(1 - prediction) * 100:.2f}%")

st.divider()

st.caption("Built using TensorFlow, CNN and Streamlit.")
# import streamlit as st

# st.title("Hello Streamlit!")
# st.write("My Cats vs Dogs project is working.")

# st.success("Streamlit is running successfully!")