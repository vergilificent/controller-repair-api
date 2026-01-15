from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#database setup
DATABASE_URL = "sqlite:///./repairs.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

#Database model (??????)
class RepairDB(Base):
    __tablename__ = "repairs"

    id = Column(Integer, primary_key=True, index=True)
    controller_type = Column(String)
    problem = Column(String)
    customer_name = Column(String)
    progress = Column(String)
    fixed = Column(Boolean, default=False)
    price = Column(Float)

#Create tables
Base.metadata.create_all(bind=engine)