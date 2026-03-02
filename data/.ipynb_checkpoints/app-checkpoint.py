import streamlit as st
import pandas as pd
import joblib
import os

# paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")

# load model & features
model = joblib.load(os.path.join(MODEL_DIR, "model_gdp_rf.pkl"))
features = joblib.load(os.path.join(MODEL_DIR, "important_features.pkl"))

st.set_page_config(page_title="World GDP Prediction", layout="centered")

st.title("🌍 World GDP Prediction System")
st.write("Predict GDP ($ per capita) using country indicators")

st.divider()

# user inputs
inputs = {}
for feature in features:
    inputs[feature] = st.number_input(
        f"{feature}",
        min_value=0.0,
        value=0.0
    )

if st.button("Predict GDP"):
    input_df = pd.DataFrame([inputs])
    prediction = model.predict(input_df)[0]
    st.success(f"💰 Predicted GDP per Capita: ${prediction:,.2f}")





import streamlit as st
import pandas as pd
import joblib  # if you have a saved model
import matplotlib.pyplot as plt

# --- Page Setup ---
st.set_page_config(
    page_title="🌍 World GDP Predictor",
    layout="wide"
)

# --- Header ---
st.title("🌍 GDP Per Capita Prediction")
st.markdown("🎯 Enter the country indicators in the sidebar to predict GDP per capita.")

# --- SIDEBAR INPUTS ---
st.sidebar.title("Inputs")  # This appears at the top of the sidebar
phones = st.sidebar.number_input("Phones (per 1000)", value=0, format="%.1f")
crops = st.sidebar.number_input("Crops (%)", value=0, format="%.1f")

# You can add more sidebar inputs here...

# --- PREDICTION LOGIC ---
predict_button = st.sidebar.button("Predict GDP")

if predict_button:
    # Example prediction logic (replace with your ML model)
    gdp_pred = 12345 + phones * 10 - crops * 5

    st.subheader("📊 Prediction Result")
    st.markdown(f"🔹 **Predicted GDP per capita:** **${gdp_pred:,.2f}**")

    # Example chart
    fig, ax = plt.subplots()
    ax.bar(["Phones", "Crops"], [phones, crops], color=['#6c5ce7','#00b894'])
    ax.set_title("Input Comparison")
    st.pyplot(fig)

else:
    st.info("🔎 Please provide inputs and click **Predict GDP**")

















