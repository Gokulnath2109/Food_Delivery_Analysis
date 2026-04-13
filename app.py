import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Food Delivery Analytics Pro",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("food.csv")
df.columns = df.columns.str.strip()
df = df.dropna()

df["TARGET"] = pd.to_numeric(df["TARGET"], errors="coerce")
df["Distance (km)"] = pd.to_numeric(df["Distance (km)"], errors="coerce")
df["Delivery_person_Ratings"] = pd.to_numeric(df["Delivery_person_Ratings"], errors="coerce")
df = df.dropna()

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.title("🎛 Filters")

traffic_filter = st.sidebar.multiselect(
    "Traffic Level",
    df["Traffic_Level"].unique(),
    default=df["Traffic_Level"].unique()
)

vehicle_filter = st.sidebar.multiselect(
    "Vehicle Type",
    df["Type_of_vehicle"].unique(),
    default=df["Type_of_vehicle"].unique()
)

df = df[
    (df["Traffic_Level"].isin(traffic_filter)) &
    (df["Type_of_vehicle"].isin(vehicle_filter))
]

# ---------------- HEADER ----------------
st.title("🍔 Food Delivery Performance Dashboard Pro")
st.caption("Real-time analytics for delivery performance optimization")

st.divider()

# ---------------- KPI SECTION ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("📦 Avg Delivery Time", f"{df['TARGET'].mean():.2f}")
col2.metric("⚡ Fastest Delivery", f"{df['TARGET'].min():.2f}")
col3.metric("🐢 Slowest Delivery", f"{df['TARGET'].max():.2f}")
col4.metric("⭐ Avg Rating", f"{df['Delivery_person_Ratings'].mean():.2f}")

st.divider()

# ---------------- MAIN GRAPHS ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Delivery Time Distribution")
    fig, ax = plt.subplots()
    ax.hist(df["TARGET"], bins=20)
    ax.set_xlabel("Time")
    ax.set_ylabel("Frequency")
    st.pyplot(fig)

with col2:
    st.subheader("📍 Distance vs Delivery Time")
    fig, ax = plt.subplots()
    ax.scatter(df["Distance (km)"], df["TARGET"])
    ax.set_xlabel("Distance (km)")
    ax.set_ylabel("Delivery Time")
    st.pyplot(fig)

st.divider()

# ---------------- ADVANCED ANALYSIS ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("🚦 Traffic Impact")
    traffic = df.groupby("Traffic_Level")["TARGET"].mean()

    fig, ax = plt.subplots()
    traffic.plot(kind="bar", ax=ax)
    ax.set_ylabel("Avg Time")
    st.pyplot(fig)

with col2:
    st.subheader("🚗 Vehicle Performance")
    vehicle = df.groupby("Type_of_vehicle")["TARGET"].mean()

    fig, ax = plt.subplots()
    vehicle.plot(kind="bar", ax=ax)
    ax.set_ylabel("Avg Time")
    st.pyplot(fig)

st.divider()

# ---------------- INSIGHTS PANEL ----------------
st.subheader("💡 AI-Style Insights")

slow_orders = df[df["TARGET"] > df["TARGET"].mean()]
fast_orders = df[df["TARGET"] <= df["TARGET"].mean()]

st.success(f"""
✔ Fast deliveries: {len(fast_orders)} orders  
❌ Slow deliveries: {len(slow_orders)} orders  
📌 Traffic is the strongest delay factor  
📌 Distance strongly impacts delivery time  
""")

# ---------------- DOWNLOAD BUTTON ----------------
csv = df.to_csv(index=False)
st.download_button(
    "📥 Download Filtered Dataset",
    csv,
    "filtered_food_data.csv",
    "text/csv"
)