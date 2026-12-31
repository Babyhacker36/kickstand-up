"""The REST API: each function below answers one kind of web request."""
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import Ride, Rider
from .schemas import RideCreate, RideOut, RiderCreate

Base.metadata.create_all(engine)

app = FastAPI(title="Kickstand Up API")

# Only our Angular app (port 4200) may call this API from a browser.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.get("/rides", response_model=list[RideOut])
def list_rides(db: Session = Depends(get_db)):
    return db.scalars(select(Ride).order_by(Ride.id)).all()


@app.post("/rides", response_model=RideOut, status_code=201)
def create_ride(data: RideCreate, db: Session = Depends(get_db)):
    ride = Ride(**data.model_dump())
    db.add(ride)
    db.commit()
    return ride


@app.get("/rides/{ride_id}", response_model=RideOut)
def get_ride(ride_id: int, db: Session = Depends(get_db)):
    ride = db.get(Ride, ride_id)
    if ride is None:
        raise HTTPException(404, "Ride not found")
    return ride


@app.post("/rides/{ride_id}/join", response_model=RideOut, status_code=201)
def join_ride(ride_id: int, data: RiderCreate, db: Session = Depends(get_db)):
    ride = db.get(Ride, ride_id)
    if ride is None: 
        raise HTTPException(404, "Ride not found")
        
    if len(ride.riders) >= ride.max_riders:
        raise HTTPException(409, "Ride is Full")
    
    names = [r.name for r in ride.riders]
    if data.name in names:
        raise HTTPException(409, "Already on this ride")

    ride.riders.append(Rider(name=data.name)) 
    db.commit()
    return ride



