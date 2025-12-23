import streamlit as st
import pickle
import pandas as pd
import base64
import os

# =================================================
# Page Config (MUST be first Streamlit command)
# =================================================
st.set_page_config(
    page_title="Gamma Rays Classification",
    layout="centered"
)

# =================================================
# Background Image + UI Styling
# =================================================
def set_background(image_path):
    if not os.path.exists(image_path):
        return

    with open(image_path, "rb") as img_file:
        encoded = base64.b64encode(img_file.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}

        /* Dark overlay for contrast */
        .stApp::before {{
            content: "";
            position: fixed;
            inset: 0;
            background: rgba(0, 0, 0, 0.70);
            z-index: -1;
        }}

        /* Title */
        h1 {{
            color: #00ffd5;
            text-align: center;
            font-weight: 700;
        }}

        /* Labels */
        label {{
            color: #ffffff !important;
            font-weight: 600;
        }}

        /* Input boxes */
        input {{
            background-color: rgba(255, 255, 255, 0.95) !important;
            color: black !important;
            border-radius: 8px !important;
        }}

        /* Predict button */
        .stButton > button {{
            width: 100%;
            background: linear-gradient(90deg, #00ffd5, #00c9a7);
            color: black;
            font-weight: bold;
            border-radius: 12px;
            padding: 0.6em;
            margin-top: 15px;
        }}

        /* Output box */
        .stSuccess, .stWarning {{
            background-color: rgba(0,0,0,0.85) !important;
            border-radius: 12px;
            text-align: center;
            font-size: 18px;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Apply background
set_background("Gamma_magic_telescope.png")

# =================================================
# Load Model
# =================================================
@st.cache_resource
def load_model():
    with open("dt_Best_gamma_rays.pkl_2", "rb") as f:
        return pickle.load(f)

model = load_model()

# =================================================
# UI
# =================================================
st.title("🌌 Gamma Rays Classification")

st.subheader("Enter Telescope Parameters")

fLength = st.number_input("fLength", value=0.0)
fWidth = st.number_input("fWidth", value=0.0)
fSize = st.number_input("fSize", value=0.0)
fConc = st.number_input("fConc", value=0.0)
fConc1 = st.number_input("fConc1", value=0.0)
fAsym = st.number_input("fAsym", value=0.0)
fM3Long = st.number_input("fM3Long", value=0.0)
fM3Trans = st.number_input("fM3Trans", value=0.0)
fAlpha = st.number_input("fAlpha", value=0.0)
fDist = st.number_input("fDist", value=0.0)

# =================================================
# Prediction
# =================================================
if st.button("Predict"):
    input_df = pd.DataFrame(
        [[
            fLength, fWidth, fSize, fConc, fConc1,
            fAsym, fM3Long, fM3Trans, fAlpha, fDist
        ]],
        columns=[
            "fLength", "fWidth", "fSize", "fConc", "fConc1",
            "fAsym", "fM3Long", "fM3Trans", "fAlpha", "fDist"
        ]
    )

    prediction = model.predict(input_df)[0]

    if prediction == "g":
        st.success("✅ Prediction: Gamma Ray (g)")
    else:
        st.warning("⚠️ Prediction: Hadron (h)")
