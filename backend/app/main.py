from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app import models, database, schemas
from app.database import engine, SessionLocal
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/users")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(username=user.username, password=user.password, role=user.role)
    db.add(db_user)
    db.commit()
    return db_user

@app.get("/doctors")
def get_doctors(db: Session = Depends(get_db)):
    return db.query(models.User).filter(models.User.role == "doctor").all()

@app.post("/appointments")
def create_appointment(appt: schemas.AppointmentCreate, db: Session = Depends(get_db)):
    a = models.Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id)
    db.add(a)
    db.commit()
    return a

@app.get("/doctor/{id}")
def doctor_appts(id: int, db: Session = Depends(get_db)):
    return db.query(models.Appointment).filter(models.Appointment.doctor_id == id).all()
