# 🚑 Emergency Service Prediction

An AI-powered Emergency Service Prediction System that predicts a patient's urgency level (High, Medium, or Low) using vital signs and clinical information. The application is built with **Python**, **Streamlit**, and a **Random Forest Classifier** to assist in hospital triage.

---

## 📌 Project Overview

Emergency departments need to quickly identify patients who require immediate medical attention. This project uses machine learning to predict patient urgency based on demographic details, clinical status, and vital signs.

The application provides:
- Patient information input
- Vital statistics input
- Urgency prediction
- Prediction confidence
- Patient summary
- Medical recommendations
- Model information dashboard

---

## 🚀 Features

- Predicts **High**, **Medium**, or **Low** urgency
- Interactive and responsive Streamlit interface
- Professional hospital-style dashboard
- Displays prediction confidence
- Patient summary card
- Medical recommendations with prescriptions and precautions
- Model information section
- Uses Random Forest Machine Learning model

---

## 🛠 Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Joblib

---

## 📂 Project Structure

```
Emergency_Service_Prediction/
│
├── app/
│   └── app.py
│
├── data/
│   └── emergency_triage.csv
│
├── models/
│   ├── random_forest.pkl
│   └── label_encoder.pkl
│
├── notebooks/
│   └── EDA.ipynb
│
├── src/
│   ├── preprocess.py
│   ├── train_model.py
│   ├── predict.py
│   └── visualization.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 📊 Input Features

The model uses the following patient information:

- Gender
- Age
- Arrival Mode
- Injury Status
- Mental Status
- Pain Status
- Pain Score (NRS)
- Systolic Blood Pressure (SBP)
- Diastolic Blood Pressure (DBP)
- Heart Rate (HR)
- Respiratory Rate (RR)
- Body Temperature (°C)
- Oxygen Saturation (SpO₂)

---

## 🎯 Prediction Classes

The model predicts one of the following urgency levels:

- 🔴 High Urgency
- 🟡 Medium Urgency
- 🟢 Low Urgency

---

## 🧠 Machine Learning Model

Algorithm:
- Random Forest Classifier

Output:
- Patient Urgency
- Prediction Confidence

---

## 💊 Application Output

After prediction, the application displays:

- Urgency Level
- Prediction Confidence
- Patient Summary
- Medical Recommendations
- Prescription Suggestions
- Precautionary Measures
- Model Information

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/mayur-8631/Emergency_Service_prediction/edit/main
```

Go to the project folder

```bash
cd Emergency_Service_Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app/app.py
```

---

## 📈 Future Improvements

- Deep Learning based prediction
- Patient history integration
- PDF report generation
- Database connectivity
- Doctor login system
- Hospital dashboard analytics
- Cloud deployment
- Real-time monitoring

---





This project is developed for educational and research purposes.
