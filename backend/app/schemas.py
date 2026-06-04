from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str
    role: str

class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
