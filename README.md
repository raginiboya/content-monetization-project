# YouTube Ad Revenue Predictor

This machine learning project estimates YouTube video ad revenue in US dollars using video performance and audience information. It compares five regression models and uses the selected Lasso model in a Streamlit app.

## Dataset

The project uses [youtube_ad_revenue_dataset.csv](youtube_ad_revenue_dataset.csv).

| Field | Description |
| --- | --- |
| `views` | Total video views |
| `likes` | Number of likes |
| `comments` | Number of comments |
| `watch_time_minutes` | Total watch time in minutes |
| `video_length_minutes` | Video duration in minutes |
| `subscribers` | Channel subscriber count |
| `category` | Video category |
| `device` | Viewer device type |
| `country` | Viewer country |
| `ad_revenue_usd` | Ad revenue in US dollars, the prediction target |

## Machine Learning Workflow

1. Remove duplicate records and unused columns.
2. Calculate engagement rate as `(likes + comments) / views`. The app uses zero when views are zero.
3. One-hot encode category, device, and country, then split the data into training and test sets.
4. Compare five regression models using R², Root Mean Squared Error (RMSE), and Mean Absolute Error (MAE).
5. Save the selected model and the feature order used for predictions.

## Model Results

**Lasso Regression** had the highest R² and lowest RMSE and MAE in the recorded comparison.

| Model | R² | RMSE (USD) | MAE (USD) |
| --- | ---: | ---: | ---: |
| Linear Regression | 0.952571 | 13.480407 | 3.111783 |
| Ridge Regression | 0.952578 | 13.479530 | 3.107150 |
| **Lasso Regression** | **0.952587** | **13.478247** | **3.075340** |
| Decision Tree | 0.898771 | 19.694058 | 5.367573 |
| Random Forest | 0.949876 | 13.858107 | 3.587764 |

[View the model comparison screenshot](screenshots/model_results.png)

> Note: these are the recorded results from the model comparison. The training notebook (`content_monetization_modeler.ipynb`) is currently empty on GitHub, so the training run is not yet reproducible from this repository; the executed notebook still needs to be uploaded.

## How to Run the Project

### 1. Download or clone the project

To download the files, use [Download ZIP](https://github.com/raginiboya/content-monetization-project/archive/refs/heads/main.zip), extract the ZIP, and open the extracted folder in VS Code.

To clone the repository with Git, run these commands.

```bash
git clone https://github.com/raginiboya/content-monetization-project.git
cd content-monetization-project
```

### 2. Install the dependencies

Run this command in a terminal opened in the project folder.

```bash
python -m pip install -r requirements.txt
```

### 3. Start the Streamlit app

```bash
python -m streamlit run app.py
```

Open the local URL printed in the terminal. The default address is [http://localhost:8501](http://localhost:8501).

### 4. Make a prediction

Enter the video metrics, choose a category, device, and country, and click **Predict Revenue**. The app displays the estimated ad revenue in USD.

![Streamlit app showing an estimated ad revenue result](screenshots/app_prediction.png)

## Project Files

| File | Purpose |
| --- | --- |
| [app.py](app.py) | Streamlit interface and prediction logic |
| [lasso_model.pkl](lasso_model.pkl) | Saved Lasso regression model |
| [features.pkl](features.pkl) | Feature names in the order expected by the model |
| [requirements.txt](requirements.txt) | Python dependencies |
| [youtube_ad_revenue_dataset.csv](youtube_ad_revenue_dataset.csv) | Project dataset |
| [content_monetization_modeler.ipynb](content_monetization_modeler.ipynb) | Training notebook file, currently empty on GitHub |
| [screenshots/](screenshots/) | App and model results screenshots |

## Technologies Used

Python, pandas, NumPy, scikit-learn, Streamlit, and Python's `pickle` module.

## Author

**Ragini Boya**
