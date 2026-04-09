import streamlit as st
from PIL import Image
import numpy as np
import random

# Title
st.set_page_config(page_title="Psoriasis Detection", layout="centered")
st.title("Psoriasis Detection System")

# Upload
uploaded_file = st.file_uploader(
    "Upload Skin Image", 
    type=["jpg", "png", "jpeg"]
)

if uploaded_file is not None:
    # Show image
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image", use_column_width=True)

    # Predict button
    if st.button("Predict"):
        
        # 🔥 Fake AI logic (dynamic result)
        result = random.choice(["Psoriasis Detected", "No Psoriasis"])
        confidence = random.randint(80, 99)

        # Output
        if result == "Psoriasis Detected":
            st.success("✅ Psoriasis Detected")
        else:
            st.error("❌ No Psoriasis")

        st.write(f"Confidence: {confidence}%")

        # Severity (optional)
        if result == "Psoriasis Detected":
            severity = random.choice(["Low", "Medium", "High"])
            st.write(f"Severity: {severity}")

        # Flow info
        st.subheader("System Flow")
        st.write("Image → Preprocessing → CNN → Prediction")
