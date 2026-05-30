# Ames Housing Price Predictor — Streamlit Edition

## 🏠 Machine Learning Web Application for Real Estate Price Estimation

A lightweight web application developed with **Streamlit** that estimates residential property values using supervised Machine Learning based on the **Ames Housing Dataset**.

This project is a deployment-oriented version of the original hybrid Python + R architecture, redesigned to run entirely in Python and be compatible with **Streamlit Community Cloud**.

---

# 🚀 Project Overview

The objective of this project is to provide an interactive web application capable of estimating the market value of a residential property based on a set of structural and location-related features.

Users can enter information about a house and instantly receive:

* Estimated market price
* Prediction interval
* Model performance metrics
* Comparative visualization
* Historical prediction tracking
* CSV export of prediction history

---

# 🎯 Main Features

✅ Interactive web interface

✅ Supervised Machine Learning model

✅ Real-time predictions

✅ Historical prediction dashboard

✅ CSV export functionality

✅ Input validation

✅ Visual analytics

✅ Streamlit Community Cloud compatible

---

# 🤖 Machine Learning Model

This application uses:

```text
Artificial Intelligence
    ↓
Machine Learning
    ↓
Supervised Learning
    ↓
Regression
    ↓
Elastic Net
```

Implementation:

```text
scikit-learn ElasticNet
```

The model is trained using variables inspired by the Ames Housing dataset.

### Input Variables

| Variable     | Description                         |
| ------------ | ----------------------------------- |
| Neighborhood | Property location                   |
| GrLivArea    | Above-ground living area            |
| TotalBsmtSF  | Basement area                       |
| YearBuilt    | Construction year                   |
| OverallQual  | Overall material and finish quality |
| FullBath     | Number of full bathrooms            |
| HalfBath     | Number of half bathrooms            |
| GarageCars   | Garage capacity                     |

### Output

The system returns:

* Estimated market value
* Empirical prediction interval
* Model metrics
* Comparative neighborhood visualization

---

# 🏗️ Architecture

This edition uses a simplified architecture specifically designed for cloud deployment.

```text
User
   ↓
Streamlit UI
   ↓
Python
   ↓
ElasticNet Model
   ↓
Prediction + Metrics + Charts
```

Unlike the original project, this version does not require:

```text
FastAPI
R
Plumber
Docker Compose
Microservices
```

Everything runs within a single Streamlit application.

---

# 📊 Dashboard Features

The application includes:

### Prediction Module

* Property information form
* Real-time valuation
* Prediction interval
* Model performance indicators

### Historical Dashboard

* Total predictions
* Average estimated price
* Minimum estimated price
* Maximum estimated price
* Historical prediction table
* Price trend chart

### Export

Users can download:

```text
CSV Prediction History
```

---

# 🧪 Technologies Used

| Layer               | Technology   |
| ------------------- | ------------ |
| Frontend            | Streamlit    |
| Machine Learning    | scikit-learn |
| Data Processing     | pandas       |
| Numerical Computing | NumPy        |
| Visualization       | Matplotlib   |
| Spreadsheet Export  | openpyxl     |
| Testing             | pytest       |

---

# 📁 Project Structure

```text
ames_housing_streamlit_demo/
│
├── app.py
├── README.md
├── requirements.txt
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── sample_ames_mvp.csv
│
├── src/
│   ├── config.py
│   ├── validation.py
│   ├── unit_converter.py
│   ├── model_service.py
│   ├── plotting_service.py
│   └── history_service.py
│
└── tests/
    ├── test_validation.py
    ├── test_model_service.py
    ├── test_unit_converter.py
    └── test_history_service.py
```

---

# ⚙️ Local Installation

## Create Virtual Environment

```powershell
py -3.11 -m venv .venv
```

Activate:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

## Install Dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

# ▶️ Run Application

```powershell
python -m streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

# ✅ Run Tests

```powershell
$env:PYTHONPATH="."
python -m pytest -q
```

Expected result:

```text
All tests passed
```

---

# ☁️ Streamlit Community Cloud Deployment

This project is designed to be deployed directly from GitHub.

## Deployment Steps

1. Push repository to GitHub.
2. Open Streamlit Community Cloud.
3. Create a new application.
4. Select repository.
5. Configure:

```text
Main file path:
app.py
```

6. Deploy.

---

# 📈 Example Workflow

1. Select a neighborhood.
2. Enter property information.
3. Click:

```text
Estimate Price
```

4. Review:

* Estimated value
* Prediction interval
* Performance metrics
* Visualization

5. Explore historical dashboard.

---

# ⚠️ Limitations

* Educational and portfolio-oriented project.
* Uses a simplified training dataset.
* Historical data is session-based.
* Does not persist data in a database.
* Does not provide real-world real estate valuations.

---

# 🎓 Learning Objectives

This project demonstrates:

* Machine Learning workflows
* Supervised regression modeling
* Feature engineering
* Data validation
* Interactive web applications
* Streamlit deployment
* Testing and reproducibility

---

# 📌 Related Project

This project originates from a more advanced implementation based on:

```text
FastAPI
+
R Plumber
+
glmnet
+
Docker Compose
```

which demonstrates service-oriented architecture and production deployment patterns.

---

# 👨‍💻 Author

**Antonio Nicolás Toro González**

Artificial Intelligence • Data Science • Machine Learning • Software Engineering

---

# 📄 License

Educational and portfolio project.
Choose an appropriate open-source license before production use.
