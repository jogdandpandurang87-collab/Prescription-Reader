from pydantic import BaseModel
from typing import List


class Prescription(BaseModel):
    patient_name: str
    doctor_name: str
    hospital_or_clinic: str
    date: str
    diagnosis: str
    medicines: List[str]
    dosage: List[str]
    duration: List[str]
    instructions: List[str]
    follow_up_required: str