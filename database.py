from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

Database_url=

engine=create_engine(Database_url,pool_pre_ping=True)

Session
