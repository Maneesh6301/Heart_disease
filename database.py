from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

DATABASE_URL="mysql+pymysql://root:123@localhost:3306/diabetes_db"

engine=create_engine(Database_url,pool_pre_ping=True)

Session
