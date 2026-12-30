from __future__ import annotations

import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, ExtraTreesRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import meanabsoluteerror, meansquarederror, r2score
from sklearn.model_selection import GridSearchCV, KFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from app.config import MODELPATH, RANDOMSTATE, TESTSIZE

FEATURECOLUMNS = ["age", "sex", "bmi", "children", "smoker", "region"]
TARGETCOLUMN = "charges"

NUMERICFEATURES = ["age", "bmi", "children"]
CATEGORICALFEATURES = ["sex", "smoker", "region"]

def buildpreprocessor() -> ColumnTransformer:
    return ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), NUMERICFEATURES),
            ("cat", OneHotEncoder(handleunknown="ignore"), CATEGORICALFEATURES),
        ],
        remainder="drop",
    )

def candidatemodels() -> list[tuple[str, Pipeline, dict]]:
    return [
        (
            "RandomForestRegressor",
            Pipeline(
                steps=[
                    ("preprocessor", buildpreprocessor()),
                    ("regressor", RandomForestRegressor(random_state=RANDOMSTATE, n_jobs=-1)),
                ]
            ),
            {
                "regressor_nestimators": [200, 400],
                "regressor_maxdepth": [None, 5, 10],
                "regressor_minsamplessplit": [2, 5],
            },
        ),
        (
            "ExtraTreesRegressor",
            Pipeline(
                steps=[
                    ("preprocessor", buildpreprocessor()),
                    ("regressor", ExtraTreesRegressor(random_state=RANDOMSTATE, n_jobs=-1)),
                ]
            ),
            {
                "regressor_nestimators": [200, 400],
                "regressor_maxdepth": [None, 5, 10],
                "regressor_minsamplessplit": [2, 5],
            },
        ),
        (
            "GradientBoostingRegressor",
            Pipeline(
                steps=[
                    ("preprocessor", buildpreprocessor()),
                    ("regressor", GradientBoostingRegressor(random_state=RANDOMSTATE)),
                ]
            ),
            {
                "regressor_nestimators": [100, 200],
                "regressor_learningrate": [0.03, 0.05, 0.1],
                "regressor_maxdepth": [2, 3, 4],
            },
        ),
        (
            "Ridge",
            Pipeline(
                steps=[
                    ("preprocessor", buildpreprocessor()),
                    ("regressor", Ridge()),
                ]
            ),
            {
                "regressor_alpha": [0.1, 1.0, 10.0, 50.0],
            },
        ),
    ]

def trainbestmodel(df: pd.DataFrame) -> dict:
    X = df[FEATURECOLUMNS].copy()
    y = df[TARGETCOLUMN].copy()

    Xtrain, Xtest, ytrain, ytest = train_test_split(
        X,
        y,
        testsize=TESTSIZE,
        random_state=RANDOMSTATE,
    )

    bestsearch = None
    bestmodelname = ""

    cv = KFold(n_splits=5, shuffle=True, random_state=RANDOMSTATE)

    for modelname, pipeline, paramgrid in candidatemodels():
        search = GridSearchCV(
            estimator=pipeline,
            paramgrid=paramgrid,
            scoring="neg_root_mean_squared_error",
            cv=cv,
            n_jobs=-1,
            error_score="raise",
        )
        search.fit(Xtrain, ytrain)

        if bestsearch is None or search.best_score > bestsearch.best_score:
            bestsearch = search
            bestmodelname = modelname

    if bestsearch is None:
        raise RuntimeError("Model training failed. No successful model was found.")

    bestmodel = bestsearch.best_estimator
    predictions = bestmodel.predict(Xtest)

    mae = meanabsoluteerror(ytest, predictions)
    rmse = np.sqrt(meansquarederror(ytest, predictions))
    r2 = r2score(ytest, predictions)

    MODELPATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(bestmodel, MODELPATH)

    return {
        "bestmodel": bestmodelname,
        "mae": round(float(mae), 2),
        "rmse": round(float(rmse), 2),
        "r2score": round(float(r2), 4),
        "bestparams": bestsearch.best_params_,
    }

def loadmodel():
    if not MODELPATH.exists():
        raise FileNotFoundError("Model not trained yet. Please call /train first.")
    return joblib.load(MODELPATH)

def predictclaim(payload: dict) -> float:
    model = loadmodel()
    inputdf = pd.DataFrame([payload], columns=FEATURECOLUMNS)
    prediction = model.predict(inputdf)[0]
    return round(float(prediction), 2)