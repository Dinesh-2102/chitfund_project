from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from ..database import SessionLocal
from ..crud import auth as crud
from ..auth_schemas import LoginRequest, CustomerLoginRequest
from app.security import get_current_user
from fastapi import Depends
from app.security import admin_only
from app.security import customer_only

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    result = crud.login_user(
        db,
        request.username,
        request.password
    )

    if not result:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return result

@router.post("/customer-login")
def customer_login(
    request: CustomerLoginRequest,
    db: Session = Depends(get_db)
):

    result = crud.customer_login(
        db,
        request.username,
        request.password
    )

    if not result:
        raise HTTPException(
            status_code=401,
            detail="Invalid customer credentials"
        )

    return result

@router.get("/dashboard")
def dashboard(user: dict = Depends(get_current_user)):
    return {
        "message": "Welcome to Dashboard",
        "user": user
    }

@router.get("/admin/dashboard")
def admin_dashboard(user: dict = Depends(admin_only)):
    return {
        "message": "Welcome Admin",
        "user": user
    }

@router.get("/customer/dashboard")
def customer_dashboard(user: dict = Depends(customer_only)):
    return {
        "message": "Welcome Customer",
        "user": user
    }