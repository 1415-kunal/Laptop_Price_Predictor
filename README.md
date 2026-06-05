# 💻 Laptop Price Prediction using Machine Learning

## 📌 Project Overview

This project predicts laptop prices based on hardware specifications using **Linear Regression**. The project covers the complete machine learning workflow, including data preprocessing, feature engineering, model building, evaluation, and deployment using Streamlit.

The goal is to estimate the market price of a laptop based on features such as RAM, CPU, storage, display characteristics, operating system, and brand information.

---

## 🚀 Features

* Data Cleaning and Preprocessing
* Exploratory Data Analysis (EDA)
* Feature Engineering
* Target Variable Transformation
* One-Hot Encoding of Categorical Features
* Pipeline Implementation using Scikit-Learn
* Linear Regression Model
* Interactive Streamlit Web Application
* Real-Time Price Prediction

---

## 📊 Dataset Features

### Categorical Features

* Company
* TypeName
* OpSys
* cpu_Brand
* cpu_Family
* Gpu_brand

### Numerical Features

* Inches
* weight_kg
* Ram_gb
* cpu_speed
* ssd_size
* hdd_size
* flash_size
* hybrid_size
* TouchScreen
* Ips_panel
* ppi

### Target Variable

* Price_IND (Laptop Price in Indian Rupees)

---

## 🛠 Feature Engineering

Several new features were extracted from the raw dataset:

### CPU Features

* CPU Brand
* CPU Family
* CPU Speed

### Storage Features

* SSD Size
* HDD Size
* Flash Storage Size
* Hybrid Storage Size

### Display Features

* TouchScreen
* IPS Panel
* Pixel Density (PPI)

### GPU Features

* GPU Brand

---

## ⚙️ Machine Learning Workflow

1. Data Cleaning
2. Exploratory Data Analysis
3. Feature Engineering
4. Target Variable Transformation using Logarithm
5. Train-Test Split
6. One-Hot Encoding using ColumnTransformer
7. Pipeline Creation
8. Linear Regression Model Training
9. Model Evaluation
10. Deployment using Streamlit

---

## 📈 Model Performance

### Algorithm Used

* Linear Regression

### Evaluation Metrics

* R² Score: ~0.86
* Mean Absolute Error (MAE): Evaluated on log-transformed target

The model explains approximately **86% of the variance** in laptop prices.

---

## 🧰 Tech Stack

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* Pickle

---

## 🌐 Streamlit Application

The project includes an interactive Streamlit dashboard where users can:

* Select laptop specifications
* Configure storage options
* Choose display features
* Predict laptop prices instantly

---

## 📂 Project Structure

```text
Laptop_Price_Prediction/
│
├── main.py
├── laptop_price_model.pkl
├── requirements.txt
├── Laptop_Price_Prediction.ipynb
├── README.md
│
└── dataset/
    └── laptop_data.csv
```

## 🎯 Learning Outcomes

Through this project, I gained hands-on experience in:

* Data Cleaning
* Feature Engineering
* Exploratory Data Analysis
* Machine Learning Pipelines
* Linear Regression
* Model Evaluation
* Streamlit Deployment
* End-to-End Machine Learning Projects

---

## 👨‍💻 Author

**Kunal Walunj**

Machine Learning Enthusiast | Data Science Learner

---

