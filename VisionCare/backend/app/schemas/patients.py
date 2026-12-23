from pydantic import BaseModel, EmailStr, Field


class PatientCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    age: int = Field(ge=0, le=130)
    gender: str = Field(min_length=1, max_length=20)
    phone: str = Field(min_length=5, max_length=50)
    email: EmailStr
    patient_id: str | None = Field(default=None, max_length=50)
    password: str | None = Field(default=None, min_length=8)


class PatientUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    age: int | None = Field(default=None, ge=0, le=130)
    gender: str | None = Field(default=None, min_length=1, max_length=20)
    phone: str | None = Field(default=None, min_length=5, max_length=50)
    email: EmailStr | None = None
    patient_id: str | None = Field(default=None, max_length=50)


class PatientOut(BaseModel):
    id: int
    patient_id: str
    name: str
    age: int | None
    gender: str | None
    phone: str | None
    email: str | None
    user_id: int


class PatientCreated(PatientOut):
    temporary_password: str | None = None
