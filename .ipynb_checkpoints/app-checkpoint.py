

# Load trained model
import joblib
model = joblib.load('model/model_gdp_rf.pkl')

import streamlit as st
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt

# -----------------------------
# Load Model & Features
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")

model = joblib.load(os.path.join(MODEL_DIR, "model_gdp_rf.pkl"))
features = joblib.load(os.path.join(MODEL_DIR, "important_features.pkl"))

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="World GDP Prediction",
    page_icon="🌍",
    layout="wide"
)

# -----------------------------
# Header Section
# -----------------------------
st.title("🌍 World GDP Prediction Dashboard")
st.markdown("### Economic Intelligence & GDP Estimation Tool")
st.markdown("---")

# -----------------------------
# Sidebar Inputs
# -----------------------------
st.sidebar.header("📊 Economic Indicators")

inputs = {}

for feature in features:
    inputs[feature] = st.sidebar.number_input(
        f"{feature}",
        min_value=0.0,
        value=0.0,
        format="%.2f"
    )

predict_button = st.sidebar.button("🚀 Predict GDP")






# -----------------------------
# Prediction Output
# -----------------------------
if predict_button:

    input_df = pd.DataFrame([inputs])
    prediction = model.predict(input_df)[0]

    st.subheader("📈 GDP Prediction Result")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Predicted GDP per Capita",
            value=f"${prediction:,.2f}"
        )

    with col2:
        if prediction > 25000:
            st.success("High Income Economy")
        elif prediction > 10000:
            st.info("Middle Income Economy")
        else:
            st.warning("Low Income Economy")

    with col3:
        st.metric(label="Model Used", value="Random Forest")

    st.markdown("---")








    

    # -----------------------------
    # Similar Countries Based on GDP
    # -----------------------------

    df = pd.read_csv("data/countries_of_the_world.csv")
    df["GDP ($ per capita)"] = pd.to_numeric(
        df["GDP ($ per capita)"], errors="coerce"
    )

    df["GDP Difference"] = abs(df["GDP ($ per capita)"] - prediction)

    similar_countries = df.sort_values("GDP Difference").head(5)

    st.subheader("🌎 Countries with Similar GDP per Capita")
    st.dataframe(
        similar_countries[["Country", "Region", "GDP ($ per capita)"]],
        use_container_width=True
    )


    # -----------------------------
    # Feature Importance Chart
    # -----------------------------
    st.subheader("📊 Feature Importance")

    importances = model.feature_importances_
    importance_df = pd.DataFrame({
        "Feature": features,
        "Importance": importances
    }).sort_values(by="Importance", ascending=True)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.barh(importance_df["Feature"], importance_df["Importance"])
    ax.set_xlabel("Importance Score")
    ax.set_title("Feature Importance (Random Forest)")
    st.pyplot(fig)

    st.markdown("---")

    # -----------------------------
    # Input Summary
    # -----------------------------
    st.subheader("🔍 Input Summary")
    st.dataframe(input_df, use_container_width=True)








# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("Developed as an End-to-End Machine Learning Project | GDP Prediction System")
