from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import schemas
from ..crud import chits as crud
from ..security import get_current_user, admin_only


router = APIRouter(
    prefix="/chits",
    tags=["Chits"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# CREATE CHIT
@router.post("/")
def create_chit(
    chit: schemas.ChitCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Create a new chit"""
    return crud.create_chit(db, chit)


# GET ALL CHITS
@router.get("/")
def get_chits(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See all chits
    Customer: See all chits (they're public info)
    """
    return crud.get_chits(db)


# GET SINGLE CHIT
@router.get("/{chit_id}")
def get_chit(
    chit_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get chit details"""
    return crud.get_chit(db, chit_id)


# UPDATE CHIT
@router.put("/{chit_id}")
def update_chit(
    chit_id: int,
    chit: schemas.ChitCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Update chit details"""
    return crud.update_chit(
        db,
        chit_id,
        chit
    )


# DELETE CHIT
@router.delete("/{chit_id}")
def delete_chit(
    chit_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Delete a chit"""
    return crud.delete_chit(
        db,
        chit_id
    )