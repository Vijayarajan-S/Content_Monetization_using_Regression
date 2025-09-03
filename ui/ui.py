import pickle
import streamlit as st
import numpy as np
import pandas as pd

# ================================
# Load the trained model
# ================================
MODEL_PATH = r"C:\Users\vijayjaga\Desktop\Content_Monetization_Project\models\linear_regression_model.pkl"

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# ================================
# Category, Device, Country & Day Options
# ================================
CATEGORY_OPTIONS = ['Tech', 'Gaming', 'Education', 'Entertainment', 'Music', 'Lifestyle']
DEVICE_OPTIONS = ['Mobile', 'Desktop', 'TV', 'Tablet', 'Console']
COUNTRY_OPTIONS = ['IN', 'US', 'UK', 'CA', 'AU']
DAY_OPTIONS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

# ================================
# Sidebar Navigation
# ================================
st.sidebar.title("Navigation")
selection = st.sidebar.radio("Go to", ["Home", "Predict"])

# ================================
# Home Page
# ================================
if selection == "Home":
    st.title("📊 Content Monetization Modeler")
    st.write("""
        This application helps you estimate your potential Ad Revenue (USD) from online content in just a few clicks! 🚀
By analyzing key performance metrics such as:

Views 👀
Likes & Comments 💬
Watch Time ⏱️
Audience Engagement 📊

…our smart Linear Regression model, trained on real-world content data, predicts how much revenue your content can generate.
Head over to the Predict page to input your content stats and see your estimated ad revenue instantly. Perfect for content creators, marketers, and analysts who want actionable insights from their data! 💡
    """)

# ================================
# Predict Page
# ================================
elif selection == "Predict":
    st.title("💡 Predict Ad Revenue (USD)")

    col1, col2 = st.columns(2)

    with col1:
     views = st.number_input("Views", min_value=0, step=1, value=0)  # int
     likes = st.number_input("Likes", min_value=0, step=1, value=0)  # int
     comments = st.number_input("Comments", min_value=0, step=1, value=0)  # int
    
     watch_time_minutes = st.number_input(
        "Watch Time (minutes)", min_value=0.0, step=1.0, value=0.0, format="%.2f"
     )  # float
    
     video_length_minutes = st.number_input(
        "Video Length (minutes)", min_value=0.0, step=0.1, value=0.0, format="%.2f"
     )  # float
    
     subscribers = st.number_input("Subscribers", min_value=0, step=1, value=0)  # int
    
     category = st.selectbox("Category", CATEGORY_OPTIONS)


    with col2:
        device = st.selectbox("Device", DEVICE_OPTIONS)
        country = st.selectbox("Country", COUNTRY_OPTIONS)
        day_of_week = st.selectbox("Day of Week", DAY_OPTIONS)
        month = st.number_input("Month (1-12)", min_value=1, max_value=12, step=1)

    # ================================
    # Auto-calculate engagement_rate & avg_watch_time
    # ================================
    if views > 0:
        engagement_rate = (likes + comments) / views
        avg_watch_time = watch_time_minutes / views
    else:
        engagement_rate = 0.0
        avg_watch_time = 0.0

    st.info(f"📊 Engagement Rate: {engagement_rate:.3f}")
    st.info(f"⏱️ Average Watch Time (minutes per view): {avg_watch_time:.2f}")

    # ================================
    # Arrange input data into DataFrame
    # ================================
    input_df = pd.DataFrame([{
        "views": views,
        "likes": likes,
        "comments": comments,
        "watch_time_minutes": watch_time_minutes,
        "video_length_minutes": video_length_minutes,
        "subscribers": subscribers,
        "category": category,         
        "device": device,             
        "country": country,           
        "day_of_week": day_of_week,  
        "month": month,
        "engagement_rate": engagement_rate,
        "avg_watch_time": avg_watch_time
    }])

    # ================================
    # Prediction
    # ================================
    if st.button("🔮 PREDICT"):
        prediction = model.predict(input_df)
        st.success(f"💰 Estimated Ad Revenue: **${prediction[0]:.2f} USD**")
