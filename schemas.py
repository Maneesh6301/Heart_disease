from pydantic import BaseModel,ConfigDict

class Patient_details(BaseModel):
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


class Predict(BaseModel):
    Prediction:int
    model_config=ConfigDict(from_attributes=True)
    