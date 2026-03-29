# Student Performance Predictor using Multiple Linear Regression

## Problem Statement

Academic performance depends on multiple factors such as study hours, attendance, and sleep duration. This project predicts student marks using these features.

## Objective

To develop a machine learning model that predicts student marks based on:

- Study Hours
- Attendance Percentage
- Sleep Hours

## Dataset Description

The dataset contains:

- study_hours
- attendance
- sleep_hours
- marks

These variables were used to train a Multiple Linear Regression model.

## Algorithm Used

Multiple Linear Regression

## Evaluation Metrics

Mean Absolute Error (MAE)

R2 Score

## Technologies Used

Python  
Pandas  
Scikit-learn  
Matplotlib

## How to Run

Install dependencies:

pip install pandas numpy matplotlib scikit-learn

Run program:

python main.py

Enter inputs when prompted.

## Example Output

Study hours = 6  
Attendance = 85  
Sleep hours = 7  

Predicted marks ≈ 64.14

## Visualizations Included

Study Hours vs Marks  
Attendance vs Marks  
Sleep Hours vs Marks

## Future Improvements

Add more features like stress level and revision time  
Increase dataset size  
Deploy as a web application