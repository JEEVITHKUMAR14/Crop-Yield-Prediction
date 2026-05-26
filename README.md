# Crop_Yield_Prediction

🌾 Project Overview
This project is a machine learning-based web application designed to predict crop yields (in hg/ha) based on various agricultural and environmental factors. By analyzing historical data regarding rainfall, temperature, pesticide usage, and specific crop types across different regions, the system provides accurate yield forecasts to aid in agricultural planning and decision-making.

The solution includes a data analysis pipeline (Jupyter Notebook) for model training and a Flask web application for user-friendly interaction.

🚀 Features
Yield Prediction: Predicts crop yield per unit area (hg/ha) based on user inputs.

Data Analysis: Comprehensive EDA and preprocessing pipeline provided in the Jupyter Notebook.

Model Comparison: Evaluates multiple regression models (Linear Regression, Lasso, Ridge, KNN, Decision Tree) to select the best performer.

Web Interface: Simple Flask-based UI for easy input of parameters and viewing predictions.

🛠️ Technologies Used
Language: Python

Web Framework: Flask

Machine Learning: Scikit-learn (v1.3.2)

Data Processing: Pandas, NumPy

Visualization: Matplotlib, Seaborn

📂 Dataset Details
The model is trained on the yield_df.csv dataset, which includes the following features:

Area: Country or region of the crop.

Item: Type of crop (e.g., Maize, Potatoes, Rice, etc.).

Year: Year of the record.

average_rain_fall_mm_per_year: Annual rainfall in millimeters.

pesticides_tonnes: Amount of pesticides used in tonnes.

avg_temp: Average temperature of the region.

Target Variable: hg/ha_yield (Yield in hectogram per hectare).
