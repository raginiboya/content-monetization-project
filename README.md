# 📊 YouTube Ad Revenue Predictor

## 📌 Project Overview

The **YouTube Ad Revenue Predictor** is a Machine Learning project designed to estimate the potential ad revenue of YouTube videos based on video performance metrics such as views, likes, comments, watch time, subscribers, and other attributes.

This project demonstrates the full Machine Learning workflow including data preprocessing, feature engineering, model training, evaluation, selection of the best model, and deployment using Streamlit.

---

## 🎯 Project Objective

The main objective of this project is to:

- Predict YouTube ad revenue using machine learning
- Compare multiple regression models
- Select the best-performing model
- Deploy the model using Streamlit
- Build a user-friendly web application

---

## 📂 Dataset Information

The dataset contains the following features:

- **views** — Total video views  
- **likes** — Number of likes  
- **comments** — Number of comments  
- **watch_time_minutes** — Total watch time  
- **video_length_minutes** — Length of video  
- **subscribers** — Channel subscribers  
- **category** — Video category  
- **device** — Device type  
- **country** — Viewer country  
- **ad_revenue_usd** — Target variable (Revenue)

---

## ⚙️ Technologies Used

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Streamlit  
- Pickle  
- VS Code  

---

## 🔧 Machine Learning Workflow

### 1️⃣ Data Preprocessing

- Removed duplicate records  
- Dropped unnecessary columns  
- Created engagement rate feature  
- Applied One-Hot Encoding  
- Split dataset into training and testing sets  

---

### 2️⃣ Models Used

The following regression models were trained and evaluated:

- Linear Regression  
- Ridge Regression  
- Lasso Regression  
- Decision Tree Regressor  
- Random Forest Regressor  

---

### 3️⃣ Model Evaluation Metrics

Models were evaluated using:

- **R² Score**
- **RMSE (Root Mean Squared Error)**
- **MAE (Mean Absolute Error)**

---

## 🏆 Best Model Selected

**Lasso Regression** was selected as the best-performing model based on lowest RMSE and MAE values.

---

## 🚀 Deployment

The trained model was deployed using **Streamlit** to create an interactive web application.

Users can:

- Enter video details
- Select category, device, and country
- Predict estimated ad revenue instantly

---

## 🖥️ How to Run the Project

Follow these steps:

### Step 1 — Install Dependencies

```bash
pip install -r requirements.txt