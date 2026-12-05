from tensorflow.keras.models import load_model
from fastapi import FastAPI,status,HTTPException,Depends
classifier = load_model("classifier.keras")


app=FastAPI()


@app.post("/result")

def prediction(age:int,sex:int,cp:int,trestbps:int,chol:int,fbs:int,restecg:int,thalach:int,exang:int,oldpeak:int,slope:int,ca:int,thal:int,target:int):
    
    result=[age,sex]
    return result



