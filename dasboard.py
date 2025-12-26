# -*- coding: utf-8 -*-

import os
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
from dotenv import load_dotenv

# ================= ENV =================
load_dotenv()
PROJECT_NAME = os.getenv("PROJECT_NAME", "Rainwater Harvesting Usage Analysis")
AUTHOR = os.getenv("AUTHOR", "Student")

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title=PROJECT_NAME,
    layout="wide"
)

# ================= HEADER =================
st.markdown(
    f"""
    <h1 style="text-align:center;">🌧️ {PROJECT_NAME}</h1>
    <p style="text-align:center; color:gray;">
    Analyze city rainwater collection data, efficiency & trends using statistics
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ================= SIDEBAR =================
st.sidebar.header("📂 Upload CSV File")
uploaded_file = st.sidebar.file_uploader(
    "Upload Rainwater Harvesting Dataset",
    type=["csv"]
)

st.sidebar.header("🔍 Filters")
selected_year = st.sidebar.selectbox("Select Year", ["All", "2023", "2024"])
run_analysis = st.sidebar.button("▶ Run Analysis")

# ================= MAIN =================
if uploaded_file and run_analysis:
    df = pd.read_csv(uploaded_file)

    if not {"Date", "Water_Collected"}.issubset(df.columns):
        st.error("CSV must contain columns: Date, Water_Collected")
        st.stop()

    df["Date"] = pd.to_datetime(df["Date"])
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.strftime("%b")

    if selected_year != "All":
        df = df[df["Year"] == int(selected_year)]

    # ================= METRIC CARDS =================
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Rows", len(df))
    c2.metric("Mean Collection", f"{df['Water_Collected'].mean():.2f}")
    c3.metric("Std Deviation", f"{df['Water_Collected'].std():.2f}")
    c4.metric("Total Water", f"{df['Water_Collected'].sum():.2f}")

    st.divider()

    # ================= LINE CHART =================
    st.subheader("📈 Rainwater Collection Trend Over Time")

    fig = px.line(
        df,
        x="Date",
        y="Water_Collected",
        markers=True,
        template="plotly_white"
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Water Collected",
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

    # ================= MONTHLY BAR =================
    st.subheader("📊 Monthly Average Collection")
    monthly_avg = df.groupby("Month")["Water_Collected"].mean().reset_index()

    fig2 = px.bar(
        monthly_avg,
        x="Month",
        y="Water_Collected",
        template="plotly_white"
    )
    st.plotly_chart(fig2, use_container_width=True)

    # ================= INSIGHTS =================
    st.subheader("🧠 Insights Summary")
    st.markdown(
        f"""
        - Average collection is **{df['Water_Collected'].mean():.2f}**
        - Data shows **moderate variability**
        - Peak values indicate **high rainfall efficiency**
        """
    )

    # ================= DOWNLOAD =================
    colA, colB = st.columns(2)
    colA.download_button(
        "⬇ Download Processed CSV",
        df.to_csv(index=False),
        file_name="processed_rainwater_data.csv",
        mime="text/csv"
    )

    colB.download_button(
        "⬇ Download Summary Report",
        f"""
        Project: {PROJECT_NAME}
        Mean: {df['Water_Collected'].mean():.2f}
        Std: {df['Water_Collected'].std():.2f}
        Total: {df['Water_Collected'].sum():.2f}
        """,
        file_name="summary_report.txt"
    )

else:
    st.info("👈 Upload CSV file and click **Run Analysis**")