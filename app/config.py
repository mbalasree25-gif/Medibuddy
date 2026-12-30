from pathlib import Path

BASEDIR = Path(file).resolve().parent.parent
DATADIR = BASEDIR / "data"
MODELDIR = BASEDIR / "models"
REPORTDIR = BASEDIR / "reports"

HEALTHDATAPATH = DATADIR / "healthdata.csv"
INSURANCEDATAPATH = DATADIR / "insurancedata.csv"
MODELPATH = MODELDIR / "bestclaimmodel.joblib"

REQUIREDHEALTHCOLUMNS = {"age", "bmi"}
REQUIREDINSURANCECOLUMNS = {"sex", "children", "smoker", "region", "charges"}

RANDOMSTATE = 42
TESTSIZE = 0.2