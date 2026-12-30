from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.analysis import performanalysis
from app.modelservice import predictclaim, trainbestmodel
from app.schemas import AnalysisResponse, PredictionRequest, PredictionResponse, TrainResponse
from app.utils import loadmergeddata

app = FastAPI(
    title="MediBuddy Insurance Claim Prediction API",
    version="1.0.0",
    description="Analysis and ML prediction API for MediBuddy insurance claim project.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root() -> dict:
    return {
        "message": "MediBuddy Insurance ML API is running",
        "docs": "/docs",
    }

@app.get("/health")
def healthcheck() -> dict:
    return {"status": "ok"}

@app.get("/analysis", response_model=AnalysisResponse)
def analysis() -> dict:
    try:
        df = loadmergeddata()
        return performanalysis(df)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

@app.post("/train", response_model=TrainResponse)
def train() -> dict:
    try:
        df = loadmergeddata()
        return trainbestmodel(df)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

@app.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest) -> dict:
    try:
        amount = predictclaim(payload.model_dump())
        return {"predictedclaimamount": amount}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc