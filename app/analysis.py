import numpy as np
import pandas as pd

def safecorr(df: pd.DataFrame, x: str, y: str) -> float:
    if df[x].nunique() <= 1 or df[y].nunique() <= 1:
        return 0.0
    value = df[[x, y]].corr().iloc[0, 1]
    return 0.0 if pd.isna(value) else round(float(value), 4)

def performanalysis(df: pd.DataFrame) -> dict:
    averagepolicyspend = round(float(df["charges"].mean()), 2)

    gendergroup = (
        df.groupby("sex")["charges"]
        .agg(["count", "mean", "median", "std"])
        .round(2)
        .fillna(0)
        .todict(orient="index")
    )

    regiongroup = (
        df.groupby("region")["charges"]
        .agg(["count", "mean", "median", "std"])
        .round(2)
        .fillna(0)
        .todict(orient="index")
    )

    childrengroup = (
        df.groupby("children")["charges"]
        .agg(["count", "mean", "median"])
        .round(2)
        .fillna(0)
        .todict(orient="index")
    )

    smokergroup = (
        df.groupby("smoker")["charges"]
        .agg(["count", "mean", "median", "std"])
        .round(2)
        .fillna(0)
        .todict(orient="index")
    )

    df = df.copy()
    df["bmicategory"] = pd.cut(
        df["bmi"],
        bins=[0, 18.5, 24.9, 29.9, np.inf],
        labels=["underweight", "normal", "overweight", "obese"],
        includelowest=True,
    )

    bmigroup = (
        df.groupby("bmicategory", observed=False)["charges"]
        .agg(["count", "mean", "median"])
        .round(2)
        .fillna(0)
        .todict(orient="index")
    )

    df["agegroup"] = pd.cut(
        df["age"],
        bins=[0, 25, 35, 45, 55, 65, np.inf],
        labels=["0-25", "26-35", "36-45", "46-55", "56-65", "65+"],
        includelowest=True,
    )

    agegroup = (
        df.groupby("agegroup", observed=False)["charges"]
        .agg(["count", "mean", "median"])
        .round(2)
        .fillna(0)
        .todict(orient="index")
    )

    bmicorr = safecorr(df, "bmi", "charges")
    agecorr = safecorr(df, "age", "charges")
    childrencorr = safecorr(df, "children", "charges")

    recommendations = [
        "Gender should not be used as a primary constraint unless strong statistical and regulatory justification exists.",
        "Smoking status is usually a major pricing factor and should be considered in risk-based policy design.",
        "BMI can help segment health risk and may support wellness-linked discounts.",
        "Age is useful for actuarial risk estimation, but policy decisions should comply with applicable insurance regulations.",
        "Region-based pricing should be used only if regional claim differences are meaningful and business-approved.",
        "Dependents can affect claim amount, but the effect should be validated against claim history before creating separate plans.",
    ]

    return {
        "averagepolicyspend": averagepolicyspend,
        "genderanalysis": {
            "summary": gendergroup,
            "businessview": "Compare average and median charges by gender. If differences are small, gender should not be treated as a constraint.",
        },
        "regionanalysis": {
            "summary": regiongroup,
            "businessview": "If regional averages differ materially, location-specific provider costs or network pricing may justify separate policy structures.",
        },
        "dependentsanalysis": {
            "summary": childrengroup,
            "correlationwithclaim": childrencorr,
            "businessview": "Number of dependents can influence claim exposure, but correlation should be checked before policy separation.",
        },
        "bmianalysis": {
            "summary": bmigroup,
            "correlationwithclaim": bmicorr,
            "businessview": "BMI gives useful health-risk information and can support wellness programs or discounts for healthier ranges.",
        },
        "smokeranalysis": {
            "summary": smokergroup,
            "businessview": "Smoking status is important because smokers often show higher claim amounts.",
        },
        "ageanalysis": {
            "summary": agegroup,
            "correlationwithclaim": agecorr,
            "businessview": "Age can influence claims and should be included as a predictive feature.",
        },
        "businessrecommendations": recommendations,
    }