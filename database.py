from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

DATABASE_URL="mysql+pymysql://root:123@localhost:3306/heart_disease"

engine=create_engine(DATABASE_URL,pool_pre_ping=True)

Session=sessionmaker(bind=engine,autoflush=False,autocommit=False)


class Base(DeclarativeBase):
    pass

def get_db():
    db=Session()
    try:
        yield db
    finally:
        db.close()


    
