# 🛍️ ShopSmart – E-Commerce Customer Purchase Prediction

An end-to-end Machine Learning application that predicts whether an e-commerce customer is likely to make a purchase during a website session.

Built with **Python, Scikit-learn and Streamlit**, ShopSmart combines customer behaviour analysis, predictive modelling and an interactive dashboard.

---

## 📌 Project Overview

ShopSmart uses customer demographics, browsing activity, shopping cart information and previous purchase history to estimate the probability of a purchase.

The application uses a trained **Logistic Regression** classification model to generate purchase probabilities and classify customers into two categories:

- **Purchase (1):** Customer is predicted to make a purchase.
- **No Purchase (0):** Customer is predicted not to make a purchase.

The application also provides model evaluation results, visualizations and prediction history.

## ✨ Key Features

- Interactive customer information form with 17 input features.
- Machine Learning-based purchase prediction.
- Purchase probability visualization using a gauge chart.
- Decision threshold loaded from the saved model artifact.
- Prediction history tracking during the app session.
- CSV export of prediction history.
- Model performance dashboard.
- Confusion matrix and classification report.
- Dedicated project documentation page.

## 🖥️ Application Screenshots

### Prediction App
![ShopSmart Prediction App](screenshots/prediction-app.png)

### Purchase Prediction Result
![Purchase Prediction Result](screenshots/prediction-result.png)

### Prediction History
![Prediction History](screenshots/prediction-history.png)

### About Project
![About Project](screenshots/about-project.png)

### Model Performance
![Model Performance](screenshots/model-performance.png)

### Model Evaluation
![Model Evaluation](screenshots/model-evaluation.png)

## 📄 Project Report

The detailed report covers the problem statement, dataset, exploratory data analysis, preprocessing, model development, evaluation, application workflow, limitations and future improvements.

[**View / Download the ShopSmart Project Report (PDF)**](reports/ShopSmart_Project_Report.pdf)

## 🧠 Machine Learning Details

| Component | Description |
|---|---|
| Learning Type | Supervised Learning |
| Problem Type | Binary Classification |
| Algorithm | Logistic Regression |
| Input Features | 17 |
| Dataset Records | 10,000 |
| Train-Test Split | 80:20 |
| Decision Threshold | 0.40 |

### Data Preprocessing

The project uses the following preprocessing techniques:

- Median imputation for missing numerical values.
- Most-frequent imputation for missing categorical values.
- One-Hot Encoding for categorical variables.
- StandardScaler for numerical feature scaling.
- Scikit-learn preprocessing pipeline.

### Model Evaluation

Performance on the held-out test dataset:

| Metric | Result |
|---|---:|
| Accuracy | 67.10% |
| Precision | 67.06% |
| Recall (Purchase class) | 96.76% |
| F1 Score (Purchase class) | 0.7922 |
| ROC-AUC | 0.7072 |

### Confusion Matrix

| Actual / Predicted | No Purchase | Purchase |
|---|---:|---:|
| No Purchase | 88 | 616 |
| Purchase | 42 | 1,254 |

**Model observation:** The model identifies most actual purchasers but has relatively low recall for non-purchasers. This indicates room for improvement in distinguishing customers who will not purchase.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning and preprocessing |
| Streamlit | Interactive web application |
| Plotly | Interactive visualizations |
| Joblib | Model serialization |
| Jupyter Notebook | Model development and experimentation |

## 📂 Repository Structure

```text
ECommerce-Customer-Purchase-Prediction-Model/
│
├── app/
│   ├── ShopSmart.py
│   └── pages/
│       ├── About_Project.py
│       └── Model_Performance.py
│
├── data/
│   └── Ecommerce_Purchase_Prediction_DataSet.csv
│
├── models/
│   └── ecommerce_purchase_model.pkl
│
├── notebooks/
│   └── customer_purchase_prediction.ipynb
│
├── reports/
│   └── ShopSmart_Project_Report.pdf
│
├── screenshots/
│   ├── about-project.png
│   ├── model-evaluation.png
│   ├── model-performance.png
│   ├── prediction-app.png
│   ├── prediction-history.png
│   └── prediction-result.png
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Yaksh2926/ECommerce-Customer-Purchase-Prediction-Model.git
```

### 2. Navigate to the project directory

```bash
cd Customer-Purchase-Prediction-Model
```

### 3. (Recommended) Create and activate a virtual environment

**Windows PowerShell:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
streamlit run app/ShopSmart.py
```

The application will open in your browser.

**Important:** The trained model artifact must be present at `models/ecommerce_purchase_model.pkl` for predictions to work. The app loads this artifact from the project root.

## 📊 Application Pages

### 1. ShopSmart Prediction App

Enter customer details and receive a purchase probability, prediction result and visualization. The app also provides prediction history and CSV export.

### 2. About Project

Explore the project overview, dataset, preprocessing methodology, workflow and technology stack.

### 3. Model Performance

Review the evaluation metrics, confusion matrix, classification report and model interpretation.

## ⚠️ Limitations

- The model produces estimates, not guaranteed purchase outcomes.
- The model has relatively low recall for the No Purchase class.
- Predictions depend on the quality and distribution of the training data.
- Model performance may change when applied to different customer populations.

## 🎯 Future Improvements

- Experiment with Random Forest, XGBoost and other classification algorithms.
- Perform hyperparameter optimization.
- Investigate class imbalance and alternative classification thresholds.
- Improve non-purchaser identification.
- Add customer segmentation and additional analytics.
- Deploy the application for public access.

## 👨‍💻 Project Information

**Project:** ShopSmart – E-Commerce Customer Purchase Prediction  
**Organization:** Sapphire IQ  
**Domain:** Machine Learning / Data Analytics  
**Application:** Streamlit

---

*Developed as a Machine Learning project for e-commerce customer purchase prediction.*
