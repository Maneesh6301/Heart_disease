❤️ Heart Disease Prediction System

📌 Project Overview

The Heart Disease Prediction System is a Machine Learning and Deep Learning-based application designed to predict whether a person is at risk of heart disease based on medical parameters.

The project uses a trained Artificial Neural Network (ANN) model built with TensorFlow and Keras. FastAPI is used to develop REST APIs that allow users to submit patient information and receive

🎯 Objectives

Predict the possibility of heart disease using patient health parameters.

Build and train a Deep Learning model using Artificial Neural Networks.

Develop REST APIs using FastAPI.

Store and manage patient information using SQLAlchemy and a database.

Provide prediction results through API endpoints.



⚙️ Application Workflow

User submits patient medical information through an API request.

FastAPI receives and validates the input data.

The input is passed to the trained ANN model.

The model generates a prediction.

SQLAlchemy manages database operations.

The API returns the prediction result as a JSON response.

🧠 Deep Learning Model

The project uses an Artificial Neural Network (ANN) for binary classification.

Model Architecture

Input Layer: 13 input features

Hidden Layer 1: 8 neurons with ReLU activation

Hidden Layer 2: 14 neurons with ReLU activation

Output Layer: 1 neuron with Sigmoid activation

Model Configuration

Optimizer: Adam

Loss Function: Binary Crossentropy

Activation Functions: ReLU and Sigmoid

Output: Binary Classification

The sigmoid output produces a probability between 0 and 1. A threshold of 0.5 is used to classify the prediction.