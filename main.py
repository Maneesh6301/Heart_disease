from tensorflow.keras.models import load_model
from fastapi import FastAPI,status,HTTPException,Depends
from schemas import Predict,Patient_details
from sqlalchemy.orm import Session,selectinload
from models import Patient
from database import get_db,Base,engine
Base.metadata.create_all(bind=engine)

classifier = load_model("classifier.keras")



app=FastAPI()


@app.post("/result")

def prediction(patient:Patient_details,db:Session=Depends(get_db)):
    new_patient=Patient(**patient.model_dump())
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient

@app.get("/deatils")

def get_patient_details(db:Session=Depends(get_db)):
    patients=db.query(Patient).all()
    return patients

