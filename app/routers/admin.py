from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import schemas
from ..crud import admin as crud
from ..security import get_current_user, admin_only


router = APIRouter(
    prefix="/admin",
    tags=["admin"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_admin(
    admin: schemas.AdminCreate,
    db: Session = Depends(get_db)
):
    return crud.create_admin(db, admin)

@router.get("/")
def get_admins(
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return crud.get_admins(db)


@router.get("/{admin_id}")
def get_admin(
    admin_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return crud.get_admin(db, admin_id)

@router.put("/{admin_id}")
def update_admin(
    admin_id: int,
    admin: schemas.AdminCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return crud.update_admin(
        db,
        admin_id,
        admin
    )

@router.delete("/{admin_id}")
def delete_admin(
    admin_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return crud.delete_admin(
        db,
        admin_id
    )

@router.get("/me")
def me(
    current_user=Depends(get_current_user)
):
    return current_user


