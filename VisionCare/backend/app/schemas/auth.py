from pydantic import BaseModel, EmailStr, Field

from app.core.roles import ADMIN, PATIENT


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    full_name: str = Field(min_length=1, max_length=255)
    role: str = Field(default=PATIENT)
    age: int | None = Field(default=None, ge=0, le=130)
    sex: str | None = Field(default=None, max_length=20)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class ForgotPasswordRequest(BaseModel):
    email: EmailStr
    new_password: str = Field(min_length=8)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str


class MeResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: str
    patient_id: int | None = None
    permissions: list[str]


ADMIN_PERMISSIONS = [
    "manage_patients",
    "upload_images",
    "run_ai_analysis",
    "generate_reports",
    "manage_appointments",
]

PATIENT_PERMISSIONS = [
    "view_own_profile",
    "view_own_reports",
    "view_own_notifications",
    "view_own_appointments",
]


def permissions_for(role: str) -> list[str]:
    if role == ADMIN:
        return list(ADMIN_PERMISSIONS)
    if role == PATIENT:
        return list(PATIENT_PERMISSIONS)
    return []
