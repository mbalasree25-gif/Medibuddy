MediBuddy Insurance Claim Analysis and Prediction

This project analyzes healthcare insurance claim drivers and trains a machine learning model to predict claim amount.

Features
• Business analysis for gender, region, dependents, BMI, smoking status, and age
• Average policy spend calculation
• Machine learning model training with validation
• Hyperparameter tuning using GridSearchCV
• Claim amount prediction API
• React dashboard for analysis, training, and prediction

Tech stack
• Backend: Python, FastAPI, scikit-learn, pandas
• Frontend: React, Vite, Axios
• Model: Tuned regression pipeline with preprocessing

Dataset setup

Place your files here:

backend/data/healthdata.csv
backend/data/insurancedata.csv

Expected columns:

healthdata.csv
id, age, bmi

insurancedata.csv
id, sex, children, smoker, region, charges

If no id column is present, both files must have the same row order and same number of rows.

Run backend

cd backend

Windows:
.venv\Scripts\activate

macOS/Linux:
source .venv/bin/activate

Install dependencies:
pip install -r requirements.txt
python run.py

Backend runs at:
http://127.0.0.1:8000

API docs:
http://127.0.0.1:8000/docs

Run frontend

Open a second terminal:
cd frontend
npm install
npm run dev

Frontend runs at:
http://127.0.0.1:5173

API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Check API status |
| GET | /analysis | Get business analysis |
| POST | /train | Train and tune model |
| POST | /predict | Predict claim amount |

GitHub upload

bash
git init
git add .
git commit -m "Initial MediBuddy insurance ML project"
git branch -M main
git remote add origin https://github.com/YOURUSERNAME/medibuddy-insurance-ml.git
git push -u origin main