# Content Monetization Using Regression

This project is a **Content Monetization Prediction** tool that estimates **ad revenue (USD)** for online content using machine learning.

The system predicts revenue based on content performance metrics such as views, likes, comments, watch time, subscribers, and audience engagement. It includes a **Streamlit web app** for easy user interaction.

---

## Features

- Predict ad revenue using **13 input features**:
  - `views`
  - `likes`
  - `comments`
  - `watch_time_minutes`
  - `video_length_minutes`
  - `subscribers`
  - `category`
  - `device`
  - `country`
  - `day_of_week`
  - `month`
  - `engagement_rate` (auto-calculated)
  - `avg_watch_time` (auto-calculated)

- Streamlit interface for **real-time predictions**.
- Handles categorical inputs like category, device, country, and day of the week.
- Automatically calculates engagement rate and average watch time per view.

---

## Preprocessing

The preprocessing steps include:

1. **Handling missing values** in numeric and categorical columns.
2. **Encoding categorical variables** (`category`, `device`, `country`, `day_of_week`) using OneHotEncoder to prepare for model training.
3. **Feature scaling** where needed for models like SVR.
4. **Feature engineering**:
   - `engagement_rate = (likes + comments) / views`
   - `avg_watch_time = watch_time_minutes / views`

All preprocessing steps are implemented in the `notebook/preprocessing.ipynb` notebook.

---

## Model Building

Three machine learning models were trained and evaluated:

1. **Linear Regression (LR)**  
2. **Support Vector Regression (SVR)**  
3. **Decision Tree Regressor (DT)**

**Evaluation & Selection:**

- Models were evaluated using **R² score** on the test dataset.
- `Linear Regression` and `Decision Tree` gave the **best R² scores**, but LR was chosen for deployment because:
  - It is **faster for prediction** in the front-end.
  - Provides **stable and interpretable results**.
  
- The trained LR model is saved as `linear_regression_model.pkl` in the `models/` folder.

---
Content_Monetization_Project/
│
├─ ui/                  # Streamlit UI scripts
│   └─ ui.py
├─ notebook/            # Jupyter notebooks for preprocessing and analysis
│   └─ preprocessing.ipynb
├─ models/              # Trained ML models (.pkl)
│   └─ linear_regression_model.pkl
├─ requirements.txt     # Python dependencies
└─ README.md


## Author & Contact

**Vijay Jaga**  
Email: vijayjaga0007@gmail.com
linkedin: https://www.linkedin.com/in/vijayarajan-selvam-62b31225a/
