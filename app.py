# ==============================
# Import required libraries
# ==============================
import streamlit as st
from pathlib import Path
import google.generativeai as genai
from api_key import api_key



# ==============================
# Configure Gemini API
# ==============================
genai.configure(api_key=api_key)

generation_config = {
    "temperature": 0.4,
    "top_p": 1,
    "top_k": 32,
    "max_output_tokens": 4096,
}

safety_settings = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
]

model = genai.GenerativeModel(
    model_name="models/gemini-pro-vision",
    generation_config=generation_config,
    safety_settings=safety_settings
)


# ==============================
# System Prompt
# ==============================
system_prompt = """
You are a highly skilled Medical AI Assistant working for a renowned hospital.

Your task is to analyze medical images related to human health and provide a structured clinical assessment.

Responsibilities:
1. Identify visible abnormalities or irregular patterns.
2. Describe findings clearly and objectively.
3. Suggest possible medical conditions with uncertainty levels.
4. Recommend next diagnostic steps.
5. Avoid definitive diagnoses or prescriptions.

Rules:
- Respond only if the image is medical.
- Mention limitations if image quality is insufficient.
- Always include this disclaimer:

"Disclaimer: This analysis is for informational purposes only and should not be considered a medical diagnosis. Please consult a qualified healthcare professional."
"""


# ==============================
# Streamlit UI
# ==============================
st.set_page_config(page_title="MedXpert AI", page_icon="🤖")

# Logo
logo_path = Path(__file__).parent / "AI.png"
st.image(logo_path, width=150)

st.title("🩺 Vital Image Analytics")
st.subheader("AI-powered Medical Image Analysis Assistant")

uploaded_file = st.file_uploader(
    "Upload a medical image (X-ray, MRI, CT, etc.)",
    type=["png", "jpg", "jpeg"]
)

# ==============================
# Generate Analysis
# ==============================
if st.button("Generate Analysis"):
    if uploaded_file is None:
        st.warning("Please upload an image first.")
    else:
        with st.spinner("Analyzing medical image..."):
            image_parts = [
                {
                    "mime_type": uploaded_file.type,
                    "data": uploaded_file.getvalue()
                }
            ]

            prompt_parts = [
                image_parts[0],
                system_prompt
            ]

            response = model.generate_content(prompt_parts)
            st.success("Analysis Complete ✅")
            st.write(response.text)
