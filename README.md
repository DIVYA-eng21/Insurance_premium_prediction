# 📌 Insurance Premium Prediction API

## 📖 Overview

This project is a production-style Machine Learning backend built using FastAPI.

It predicts insurance risk level and returns:

- Risk Category (Low / Medium / High)
- Probability Score for each risk class

The system includes proper input validation, structured response models, configuration separation, and modular prediction logic.

---

## 🏗️ Project Architecture

```
insurance_risk_prediction/
│
├── app.py
│
├── model/
│   ├── model.pkl
│   └── predict.py
│
├── schema/
│   ├── user_input.py
│   └── prediction_response_validate.py
│
├── config/
│   └── city_tier.py
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🎯 What This API Does

The API accepts structured user input and returns:

- Predicted risk category
- Probability score for each risk class

The response is validated using a Pydantic response model to ensure consistent API behavior.

---

## 📥 Input Fields

The API expects the following user inputs:

- `age`
- `weight`
- `height`
- `income_lpa`
- `smoker` (yes/no)
- `city`
- `occupation`

The system internally derives additional features required for model prediction.

---

## 🧠 Model Details

- Model Type: Classification Model
- Saved As: `model.pkl`
- Loaded Inside: `predict.py`
- Output:
  - Predicted Risk Label
  - Class Probability Distribution

Prediction logic is separated from API logic for maintainability and scalability.

---

## 🛡️ Validation Layer (Schema)

### `user_input.py`

Validates:
- Data types
- Required fields
- Input constraints

### `prediction_response_validate.py`

Ensures API always returns structured output:
- prediction label
- probability scores

This prevents inconsistent API responses.

---

## ⚙️ Configuration Layer

### `city_tier.py`

Contains city-to-tier mapping used during feature transformation.

This prevents hardcoding logic inside business logic files.

---

## 🚀 How to Run the Project

### 1️⃣ Clone the repository

```
git clone <your-repo-link>
cd insurance_risk_prediction
```

### 2️⃣ Create virtual environment

```
python -m venv myenv
```

### 3️⃣ Activate environment (Windows)

```
myenv\Scripts\activate
```

### 4️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 5️⃣ Run FastAPI server

```
uvicorn app:app --reload
```

API will start at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## 📤 Example API Response

```json
{
  "prediction": "Medium",
  "probabilities": {
    "Low": 0.15,
    "Medium": 0.70,
    "High": 0.15
  }
}
```

---

## 📦 Dependencies

All required libraries are listed in:

```
requirements.txt
```

Install using:

```
pip install -r requirements.txt
```

---

## 🔐 License

This project is licensed under the terms specified in the `LICENSE` file.

---

## 👩‍💻 Author

Divya  
BTech ECE | Machine Learning & AI Enthusiast  
NIT Srinagar  
