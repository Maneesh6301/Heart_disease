from pydantic import BaseModel,ConfigDict

class Patient(BaseModel):
    age:int
    sex:int
    cp:int
    trestbps:int
    chol:int
    bs:int
    restecg:int
    thalach:int
    exang:int
    oldpeak:int
    slope:int
    ca:int
    thal:int
    target:int


class predict(BaseModel):
    Prediction:int
    model_config=ConfigDict(from_attributes=True)
    