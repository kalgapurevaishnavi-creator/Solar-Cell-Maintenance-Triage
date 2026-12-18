
import streamlit as st
import numpy as np
import tensorflow as tf
from PIL import Image

st.set_page_config(
    page_title="Solar Cell Maintenance Triage",
    page_icon="☀️",
    layout="centered"
)

st.title("☀️ Solar Cell Maintenance Triage")
st.write("AI-based Solar Cell Image Classification")

st.warning(
    "Experimental prototype. Predictions are not validated "
    "maintenance or safety decisions."
)

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(
        "models/original_cnn.keras"
    )

model = load_model()

uploaded_file = st.file_uploader(
    "Upload a solar cell image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("L")
    st.image(image, caption="Uploaded Solar Cell Image")

    resized_image = image.resize((300, 300))
    image_array = np.array(resized_image).astype("float32") / 255.0
    image_array = np.expand_dims(image_array, axis=(0, -1))

    if st.button("Analyze Image"):
        predictions = model.predict(image_array, verbose=0)
        predicted_class = int(np.argmax(predictions[0]))

        labels = {
            0: "0.0",
            1: "0.333",
            2: "0.667",
            3: "1.0"
        }

        st.subheader("Prediction Result")
        st.write("Predicted ELPV label:", labels[predicted_class])
        st.write(
            "Model confidence:",
            f"{float(np.max(predictions[0])) * 100:.2f}%"
        )
        st.caption(
            "ELPV annotation category, not measured power loss."
        )
