import pandas as pd
from app.config import (
    HEALTHDATAPATH,
    INSURANCEDATAPATH,
    REQUIREDHEALTHCOLUMNS,
    REQUIREDINSURANCECOLUMNS,
)

def normalizecolumns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "")
        .str.replace(".", "", regex=False)
    )
    return df

def validatecolumns(df: pd.DataFrame, requiredcolumns: set[str], datasetname: str) -> None:
    missing = requiredcolumns - set(df.columns)
    if missing:
        raise ValueError(
            f"{datasetname} is missing required columns: {sorted(missing)}. "
            f"Available columns: {sorted(df.columns)}"
        )

def loadmergeddata() -> pd.DataFrame:
    healthdf = normalizecolumns(pd.readcsv(HEALTHDATAPATH))
    insurancedf = normalizecolumns(pd.readcsv(INSURANCEDATAPATH))

    validatecolumns(healthdf, REQUIREDHEALTHCOLUMNS, "healthdata.csv")
    validatecolumns(insurancedf, REQUIREDINSURANCECOLUMNS, "insurancedata.csv")

    if "id" in healthdf.columns and "id" in insurancedf.columns:
        df = pd.merge(insurancedf, healthdf, on="id", how="inner")
    else:
        if len(healthdf) != len(insurancedf):
            raise ValueError(
                "No common 'id' column found and dataset row counts differ. "
                "Add an 'id' column to both datasets or ensure equal row order and length."
            )
        df = pd.concat(
            [
                insurancedf.resetindex(drop=True),
                healthdf[["age", "bmi"]].resetindex(drop=True),
            ],
            axis=1,
        )

    requiredfinal = {"age", "sex", "bmi", "children", "smoker", "region", "charges"}
    validatecolumns(df, requiredfinal, "merged dataset")

    df = df.dropna(subset=list(requiredfinal)).copy()

    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df["bmi"] = pd.to_numeric(df["bmi"], errors="coerce")
    df["children"] = pd.to_numeric(df["children"], errors="coerce")
    df["charges"] = pd.to_numeric(df["charges"], errors="coerce")

    df = df.dropna(subset=["age", "bmi", "children", "charges"])

    for col in ["sex", "smoker", "region"]:
        df[col] = df[col].astype(str).str.strip().str.lower()

    return df