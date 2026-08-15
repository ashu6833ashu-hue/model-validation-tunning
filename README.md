# AI & ML Task 3 - Model Validation, Overfitting Control & Hyperparameter Tuning

## Project Overview

This project focuses on improving the reliability and generalization performance of a California Housing Price Prediction system.

The main objectives are:

- Detect overfitting
- Apply cross-validation
- Perform hyperparameter tuning
- Control Decision Tree complexity
- Compare different regression models
- Select the best-performing model based on RMSE and R²

## Dataset

Dataset: California Housing Dataset

Target Variable:
- Median House Value

The dataset contains housing and location-related features such as:

- Median Income
- Housing Median Age
- Total Rooms
- Total Bedrooms
- Population
- Households
- Latitude
- Longitude
- Ocean Proximity

## Models Used

The following models were evaluated:

1. Linear Regression
2. Ridge Regression
3. Decision Tree Regression
4. Tuned Decision Tree Regression

## Validation and Tuning

Five-fold Cross-Validation was used to obtain a more reliable estimate of model performance.

GridSearchCV was used to tune the Decision Tree hyperparameters:

- `max_depth`
- `min_samples_split`

Best parameters:

- `max_depth = 10`
- `min_samples_split = 20`

Best Cross-Validation RMSE:

- `61,824.52`

## Overfitting Analysis

The unrestricted Decision Tree showed strong overfitting:

- Training RMSE: 0.00
- Testing RMSE: 69,175.77
- Training R²: 1.0000
- Testing R²: 0.6348

After hyperparameter tuning:

- Training RMSE: 50,424.76
- Testing RMSE: 60,795.53
- Training R²: 0.8098
- Testing R²: 0.7179

The tuned model achieved better performance on unseen data and reduced the effect of overfitting.

## Final Model

The Tuned Decision Tree was selected as the final model because it provided the best testing performance among the evaluated models.

Final Test RMSE:

`60,795.53`

Final Test R²:

`0.7179`

## Project Files

- `MODEL_VALIDATION_TUNING.ipynb` - Main Jupyter Notebook
- `Task3_Model_Validation_Report.pdf` - Final Task 3 report
- `Task3_Model_Validation_Report.py` - Script used to generate the PDF
- `output/` - Model results, cross-validation results and visualizations
- `data/` - Dataset

## Technologies Used

- Python
- Jupyter Notebook
- pandas
- NumPy
- scikit-learn
- matplotlib
- ReportLab
