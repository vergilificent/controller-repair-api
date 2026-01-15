from fastapi import FastAPI, HTTPException, status, Path, Depends
from typing import Optional
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import SessionLocal, RepairDB

#opens a database session provides it to endpoints and then closes it when done
def get_db():
    db = SessionLocal()
    try:
        yield db #provides a session to the endpoint and waits
    finally:
        db.close() #for closing the database no matter what happens

#makes fastapi instance
app = FastAPI()

#data model for creating a new repair profile
class Profile(BaseModel):
    controller_type: str
    problem: str
    customer_name: str
    progress: str
    price: float
#data model for updating an existing repair profile, all fields are optional
class UpdateProfile(BaseModel):
    controller_type: Optional[str] = None
    problem: Optional[str] = None
    customer_name: Optional[str] = None
    progress: Optional[str] = None
    fixed: Optional[bool] = None
    price: Optional[float] = None

#first thing you see
@app.get("/")
def root():
    return{"Message":"/docs to start or /broken_controller/"}

#shows all profiles from repairdb file
@app.get("/broken_controller/")
def all_profiles(db: Session = Depends(get_db)):
    existing_repair = db.query(RepairDB).all()
    return existing_repair


#create profile for broken controller
@app.post("/broken_controller/{repair_id}", status_code=status.HTTP_201_CREATED)
def create_profile(repair_id:int, profile: Profile, db: Session = Depends(get_db)):
    #the appropiately named existing variable, to check if the user exists or not and it searches in the repairs.db file
    existing = db.query(RepairDB).filter(RepairDB.id == repair_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="profile already exists")
    #create new repair
    new_repair = RepairDB(
        id=repair_id,
        controller_type=profile.controller_type,
        problem=profile.problem,
        customer_name=profile.customer_name,
        progress=profile.progress,
        price=profile.price
    )
    db.add(new_repair)
    db.commit()

    return {"message": "profile created", "id": repair_id}

    

#check if the profile already exists and search for it, mainly used to update the progress field
@app.get("/broken_controller/{repair_id}")
def search_for_profile(repair_id: int, db: Session = Depends(get_db)):
    repair = db.query(RepairDB).filter(RepairDB.id == repair_id).first()
    if not repair:
        raise HTTPException(status_code=404, detail="profile doesn't exist")
    return repair

#update profile
@app.put("/broken_controller/{repair_id}")
def update_profile(repair_id:int, profile:UpdateProfile, db: Session = Depends(get_db)):
    #find repair or profile
    repair = db.query(RepairDB).filter(RepairDB.id == repair_id).first()
    if not repair:
        raise HTTPException(status_code=404, detail="profile doesn't exist")
    
    #update fields if provided with said fields
    if profile.controller_type is not None:
        repair.controller_type = profile.controller_type
    if profile.problem is not None:
        repair.problem = profile.problem
    if profile.progress is not None:
        repair.progress = profile.progress
    if profile.fixed is not None:
        repair.fixed = profile.fixed
    if profile.price is not None:
        repair.price = profile.price

    db.commit()
    db.refresh(repair)

    return {"message":"profile updated", "updated_profile":repair}

#delete profile 
@app.delete("/broken_controller/{repair_id}")
def delete_profile(repair_id:int, db: Session = Depends(get_db)):
    repair = db.query(RepairDB).filter(RepairDB.id == repair_id).first()
    if not repair:
        raise HTTPException(status_code=404, detail="no profile found")
    
    db.delete(repair)
    db.commit()

    return {"message": "Profile has been deleted", "deleted_profile":repair_id}