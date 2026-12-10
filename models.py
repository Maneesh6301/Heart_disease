from sqlalchemy import Integer,Float,String
from sqlalchemy.orm import Mapped,mapped_column,relationship
from database import Base

class Patient(Base):
    __tablename__="Patients"
    Patient_id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    age:Mapped[int]=mapped_column(Integer)
    sex:Mapped[int]=mapped_column(Integer)
    cp:Mapped[int]=mapped_column(Integer)
    trestbps:Mapped[int]=mapped_column(Integer)
    chol:Mapped[int]=mapped_column(Integer)
    bs:Mapped[int]=mapped_column(Integer)
    thalach:Mapped[int]=mapped_column(Integer)
    exang:Mapped[int]=mapped_column(Integer)
    oldpeak:Mapped[int]=mapped_column(Integer)
    slope:Mapped[int]=mapped_column(Integer)
    ca:Mapped[int]=mapped_column(Integer)
    thal:Mapped[int]=mapped_column(Integer)




