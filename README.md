# Rainfall Prediction Using Machine Learning

## Project Overview

This project focuses on predicting rainfall occurrence using Machine Learning techniques and historical Indian weather data.

The system analyzes weather and geographical parameters such as temperature, wind speed, air pressure, season, and location details to predict whether rainfall will occur or not.

The project includes:

* Data preprocessing
* Exploratory Data Analysis (EDA)
* Multiple Machine Learning models
* Hyperparameter tuning
* Model evaluation
* Streamlit web application deployment

---

# Problem Statement

The objective of this project is to build a Machine Learning model that predicts rainfall occurrence based on weather and geographical features.

The model helps analyze rainfall patterns and can be useful for:

* Weather forecasting
* Agriculture planning
* Climate analysis
* Environmental monitoring

---

# Dataset Information

The dataset contains Indian weather-related information including:

* Date of record
* Month
* Season
* Station name
* State
* District
* Average temperature
* Minimum temperature
* Maximum temperature
* Wind speed
* Air pressure
* Elevation
* Latitude
* Longitude
* Rainfall values

---

# Machine Learning Workflow

## 1. Data Preprocessing

The following preprocessing steps were performed:

* Handling missing values
* Checking duplicate values
* Encoding categorical features
* Creating target variable
* Feature-target separation
* Train-test splitting

---

## 2. Exploratory Data Analysis (EDA)

Several visualizations were created to understand the dataset:

* Rainfall distribution plot
* Seasonal rainfall analysis
* Temperature analysis
* Correlation heatmap

---

## 3. Machine Learning Models Used

The following classification algorithms were trained and evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
4. K-Nearest Neighbors (KNN)
5. Support Vector Machine (SVM)

---

# Model Evaluation Metrics

The models were evaluated using:

* Accuracy Score
* Precision Score
* Recall Score
* F1 Score
* Confusion Matrix

---

# Model Comparison

| Model               | Accuracy | Precision | Recall | F1 Score |
| ------------------- | -------- | --------- | ------ | -------- |
| Logistic Regression | 78.26%   | 72.56%    | 62.81% | 67.34%   |
| Decision Tree       | 82.69%   | 75.96%    | 75.30% | 75.63%   |
| Random Forest       | 87.10%   | 83.45%    | 79.63% | 81.50%   |
| SVM                 | 64.95%   | 64.44%    | 3.92%  | 7.39%    |
| KNN                 | 80.71%   | 75.89%    | 67.29% | 71.34%   |

---

# Final Model Selection

The Random Forest Classifier achieved the best overall performance among all trained models.

Final selected model:

## Random Forest Classifier

Reasons for selection:

* Highest accuracy
* Better precision and recall
* Strong F1-score
* Better generalization performance

---

# Hyperparameter Tuning

Hyperparameter tuning was performed using GridSearchCV to optimize the Random Forest model.

Parameters tuned:

* n_estimators
* max_depth
* min_samples_split

This improved model performance and prediction capability.

---

# Streamlit Web Application

A Streamlit web application was developed to make rainfall prediction interactive.

The application allows users to:

* Enter weather details
* Predict rainfall occurrence instantly

---

# Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Streamlit
* Pickle

---

# Project Structure

```
ML_PROJECT/
│
├── app/
│   └── app.py
│
├── models/
│   └── rainfall_prediction_model.pkl
│
├── notebooks/
|   └── rainfall_prediction.ipynb
│
├── dataset/
|   └── india_weather_rainfall_data.xlsx
│
├── requirements.txt
│
└── README.md
```

---

# How to Run the Project

## 1. Clone the Repository

```bash
git clone <repository-link>
```

## 2. Install Required Libraries

```bash
pip install -r requirements.txt
```

## 3. Run Streamlit Application

```bash
python -m streamlit run app/app.py
```

---

# Future Improvements

Possible future enhancements:

* Real-time weather API integration
* Improved UI design
* Cloud deployment
* Advanced ensemble models
* Rainfall amount prediction

---

# Conclusion

This project demonstrates how Machine Learning techniques can be effectively applied to rainfall prediction using historical weather data.

Among all models, the Random Forest Classifier achieved the best performance and was selected as the final prediction model.

The project successfully combines data preprocessing, visualization, machine learning, evaluation, and deployment into a complete end-to-end ML solution.
