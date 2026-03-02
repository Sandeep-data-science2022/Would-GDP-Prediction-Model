import sys
import os
# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import helper


import streamlit as st
import pandas as pd
import sys
import os
import pandas as pd
import helper
from helper import HelperClass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(BASE_DIR, "data", "countries_of_the_world.csv")

df = pd.read_csv(file_path)


helper.HelperClass.basic_counts(df)

st.set_page_config(layout="wide")

st.title("📈 Data Insights Dashboard")

# =========================
# Sidebar - File Upload
# =========================
st.sidebar.title("📂 Data Uploader")

file = st.sidebar.file_uploader("Upload CSV File", type=["csv"])

if file is not None:

    df = pd.read_csv(file)

    # Basic counts
    region, countries, countries_counts = HelperClass.basic_counts(df)

    st.sidebar.success("File Uploaded Successfully ✅")
    st.sidebar.write("🌍 Total Regions:", region)
    st.sidebar.write("🏳 Total Countries:", countries)
    st.sidebar.write("📊 Countries Per Region:", countries_counts)

    if st.sidebar.button("🚀 Show Analysis Dashboard"):

        df = HelperClass.ConvertToFloatAndFillMissValues(df)

        st.divider()

        # =========================
        # Data Preview
        # =========================
        st.subheader("📄 Dataset Preview")
        st.dataframe(df)

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📊 Average GDP, Literacy, Agriculture Per Region")
            result = HelperClass.AverageRegionsGDPLiteracyAgriculture(df)
            st.dataframe(result)

        with col2:
            st.subheader("📈 Data Aggregation Per Region")
            data_agg = HelperClass.DataAgg(df)
            st.dataframe(data_agg)

        st.divider()

        # =========================
        # Charts
        # =========================

        st.subheader("🏆 Top 15 Countries by GDP Per Capita")
        HelperClass.plot_gdp_bar_chart(df)

        st.subheader("🌏 Top 5 Asian Countries: GDP & Literacy")
        HelperClass.AsiaFiveRegionGDP(df)

        st.subheader("🌍 Top 5 Countries GDP Per Each Region")
        HelperClass.EachReginGDP(df)

else:
    st.info("Please upload a CSV file from the sidebar to begin analysis.")
