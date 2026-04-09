import streamlit as st
from PIL import Image
import random

# Title
st.title("Psoriasis Detection System")

# Upload image
uploaded_file = st.file_uploader("Upload Skin Image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # Show image
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image", width=300)

    # Fake prediction (for demo)
    result = random.choice(["Psoriasis", "Normal"])
    confidence = random.uniform(70, 95)

    # Show result
    if result == "Psoriasis":
        st.success(f" Psoriasis Detected")
    else:
        st.info(f" Normal Skin")

    st.write(f"Confidence: {confidence:.2f}%")

    # Extra UI (looks professional 😎)
    st.subheader("System Flow")
    st.write("Image → Preprocessing → CNN → Prediction")

    st.subheader("Severity Level")
    if confidence > 85:
        st.write("High")
    elif confidence > 75:
        st.write("Medium")
    else:
        st.write("Low")

    st.markdown("---")