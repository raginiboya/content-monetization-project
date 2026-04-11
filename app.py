import streamlit as st
import pickle
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="YouTube Ad Revenue Predictor",
    page_icon="📊",
    layout="centered"
)

# Load model
with open('lasso_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Load feature columns
with open('features.pkl', 'rb') as file:
    feature_columns = pickle.load(file)

# Title and description
st.title("📊 YouTube Ad Revenue Predictor")
st.write("Enter video details to predict estimated ad revenue.")

# Numerical inputs
views = st.number_input("Views", min_value=0, value=50000)
likes = st.number_input("Likes", min_value=0, value=4000)
comments = st.number_input("Comments", min_value=0, value=300)
watch_time_minutes = st.number_input("Watch Time (minutes)", min_value=0, value=120000)
video_length_minutes = st.number_input("Video Length (minutes)", min_value=1, value=10)
subscribers = st.number_input("Subscribers", min_value=0, value=250000)

# Engagement rate
engagement_rate = (likes + comments) / views if views > 0 else 0

# Category selection
category = st.selectbox(
    "Category",
    ["Entertainment", "Gaming", "Music", "Tech"]
)

# Device selection
device = st.selectbox(
    "Device",
    ["Mobile", "TV", "Tablet"]
)

# Country selection
country = st.selectbox(
    "Country",
    ["IN", "US", "UK", "CA"]
)

# Prediction button
if st.button("Predict Revenue"):
    input_data = {
        'views': views,
        'likes': likes,
        'comments': comments,
        'watch_time_minutes': watch_time_minutes,
        'video_length_minutes': video_length_minutes,
        'subscribers': subscribers,
        'engagement_rate': engagement_rate
    }

    # Add category columns
    for col in feature_columns:
        if "category_" in col:
            input_data[col] = 1 if col == f"category_{category}" else 0

    # Add device columns
    for col in feature_columns:
        if "device_" in col:
            input_data[col] = 1 if col == f"device_{device}" else 0

    # Add country columns
    for col in feature_columns:
        if "country_" in col:
            input_data[col] = 1 if col == f"country_{country}" else 0

    # Convert to DataFrame
    input_df = pd.DataFrame([input_data])

    # Match training columns
    input_df = input_df.reindex(columns=feature_columns, fill_value=0)

    # Predict
    prediction = model.predict(input_df)

    # Show result
    st.success(f"💰 Estimated Ad Revenue: ${prediction[0]:.2f}")

# Footer
st.markdown("---")
st.markdown("Developed by **Ragini Boya** | Machine Learning Project 🚀")