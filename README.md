# 🚗 Car Price Prediction

A machine learning web application that predicts the selling price of a used car based on its specifications. The project follows an end-to-end machine learning workflow, including data preprocessing, exploratory data analysis (EDA), model training, evaluation, and deployment using Streamlit.

## 🌐 Live Demo

**Try the application here:**

🔗 https://car-price-prediction-n3swuabiutwh62xshjn3zs.streamlit.app/

---

## 📌 Project Overview

The objective of this project is to predict the selling price of a used car using historical vehicle data. The model considers various factors such as the manufacturing year, present price, kilometers driven, fuel type, seller type, transmission, and previous ownership to generate accurate price predictions.

Multiple regression algorithms were trained and evaluated, with **Random Forest Regressor** selected as the final model due to its superior performance.

---

## ✨ Features

- Predicts used car selling prices instantly
- Interactive Streamlit web application
- Real-time machine learning predictions
- User-friendly interface
- Deployed on Streamlit Community Cloud

---

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Deployment:** Streamlit
- **Tools:** Jupyter Notebook, VS Code, Git, GitHub

---

## 📂 Project Structure

```
car-price-prediction/
│
├── app.py
├── project.ipynb
├── car_data.csv
├── car_price_prediction_model.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Workflow

- Data Collection
- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Model Training
- Model Evaluation
- Model Deployment

---

## 📊 Model Performance

The performance of multiple regression algorithms was compared using standard regression metrics.

| Model | MAE | RMSE | R² Score |
|--------|-----:|------:|---------:|
| Linear Regression | 1.2219 | 1.8793 | 0.8467 |
| **Random Forest Regressor** | **0.6230** | **0.9349** | **0.9621** |

### Final Model

The **Random Forest Regressor** was selected because it achieved:

- **R² Score:** **0.9621**
- **Mean Absolute Error (MAE):** **0.6230**
- **Root Mean Squared Error (RMSE):** **0.9349**

These results indicate that the model explains approximately **96% of the variance** in car prices while maintaining a low prediction error, making it well-suited for estimating used car values.

---

## 🚘 Input Features

The model predicts the selling price based on:

- Car Name
- Manufacturing Year
- Present Price
- Kilometers Driven
- Fuel Type
- Seller Type
- Transmission
- Number of Previous Owners

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/Rishit925/Car-Price-Prediction.git
```

### Navigate to the project directory

```bash
cd Car-Price-Prediction
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

---

## 🔮 Future Improvements

- Hyperparameter tuning
- Feature importance visualization
- FastAPI integration
- Docker containerization
- AWS deployment

---

## 👨‍💻 Author

**Rishit Mahindru**

**GitHub:** https://github.com/Rishit925

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub.
