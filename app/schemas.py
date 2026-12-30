from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    age: int = Field(..., ge=0, le=120)
    sex: str = Field(..., minlength=1)
    bmi: float = Field(..., gt=0, le=100)
    children: int = Field(..., ge=0, le=20)
    smoker: str = Field(..., minlength=1)
    region: str = Field(..., minlength=1)

class PredictionResponse(BaseModel):
    predictedclaimamount: float

class TrainResponse(BaseModel):
    bestmodel: str
    mae: float
    rmse: float
    r2score: float
    bestparams: dict

class AnalysisResponse(BaseModel):
    averagepolicyspend: float
    genderanalysis: dict
    regionanalysis: dict
    dependentsanalysis: dict
    bmianalysis: dict
    smokeranalysis: dict
    ageanalysis: dict
    businessrecommendations: list[str]