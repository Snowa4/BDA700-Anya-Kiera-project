Heart Disease Prediction Application

Project Description
This project focuses on developing a machine learning classification application that predicts whether a person has heart disease based on different health related measurements. The project uses the Cleveland Heart Disease dataset and a Logistic Regression model to classify individuals into two categories: no heart disease or heart disease present.

The model is trained using Python and Scikit-learn. A Streamlit application is also created to allow users to enter health related information and receive a prediction based on the trained model.

Dataset
The project uses the UCI Heart Disease dataset (Cleveland Cohort). The dataset contains patient information and several health-related measurements like, Age, Sex, Chest pain type, Resting blood pressure, Cholesterol, Fasting blood sugar, Resting electrocardiographic results, Maximum heart rate, and Exercise-induced angina.

The original target variable contains values from 0 to 4. These values are converted into two categories so binary classification could be done.

0: No heart disease
1: Heart disease present

Machine Learning Model
Logistic Regression to make the classifications. The dataset is divided into training and testing sets. The model is trained using the training data (80%) and evaluated using the testing data (20%).

Model Evaluation
The model is evaluated using accuracy, precision, recall, F1-score, and Confusion Matrix. The trained model is saved using Joblib format and loaded into the Streamlit application for making predictions.

Streamlit Application
The Streamlit application allows users to enter patient information through different input fields. Once the user submits the information, the application uses the Logistic Regression model to form a prediction. The application provides two possible outcomes. Either No heart disease detected or Heart disease detected.

Project Files
classification_app.py: Streamlit application used to make predictions.
classification_model.joblib: Saved machine learning model.
requirements.txt: Contains the required Python libraries.
README.md: Project description and instructions.
