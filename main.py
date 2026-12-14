from tensorflow.keras.models import load_model
from fastapi import FastAPI,status,HTTPException,Depends
from schemas import Predict,Patient_details
from sqlalchemy.orm import Session,selectinload
from models import Patient
from database import get_db,Base,engine
Base.metadata.create_all(bind=engine)

classifier = load_model("classifier.keras")



app=FastAPI()


@app.post("/result",status_code=status.HTTP_202_ACCEPTED)

def prediction(patient:Patient_details,db:Session=Depends(get_db)):
    new_patient=Patient(**patient.model_dump())
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    features=[
        new_patient.age,
        new_patient.sex,
        new_patient.cp,
        new_patient.trestbps,
        new_patient.chol,
        new_patient.fbs,
        new_patient.restecg,
        new_patient.thalach,
        new_patient.exang,
        new_patient.oldpeak,
        new_patient.slope,
        new_patient.ca,
        new_patient.thal
    ]
    result=classifier.predict([features])

    prediction_result=int(result[0][0]>=0.5)

    return {
        "Patient_id":new_patient.id,
        "Prediction":prediction_result,
        "result":"Heart Disease Detected" if prediction_result ==1 else "No Heart Disease"
    }


@app.get("/deatils",response_model=Predict,status_code=status.HTTP_202_ACCEPTED)

def get_patient_details(db:Session=Depends(get_db)):
    patients=db.query(Patient).all()
    return patients

