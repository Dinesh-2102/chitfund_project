from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import schemas
from ..crud import dividends as crud
from ..security import get_current_user, admin_only


router = APIRouter(
    prefix="/dividends",
    tags=["Dividends"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# CREATE DIVIDEND
@router.post("/")
def create_dividend(
    dividend: schemas.DividendCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Create a new dividend record"""
    return crud.create_dividend(
        db,
        dividend
    )


# GET ALL DIVIDENDS
@router.get("/")
def get_dividends(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See all dividends
    Customer: See only their own dividends
    """
    if current_user.get("role") == "admin":
        # Admin sees all dividends
        return crud.get_dividends(db)
    else:
        # Customer sees only their own dividends
        customer_id = current_user.get("customer_id")
        return crud.get_dividends(db, customer_id=customer_id)


# GET SINGLE DIVIDEND
@router.get("/{dividend_id}")
def get_dividend(
    dividend_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See any dividend record
    Customer: See only their own dividend records
    """
    dividend = crud.get_dividend(db, dividend_id)
    
    if not dividend:
        raise HTTPException(status_code=404, detail="Dividend not found")
    
    # Check if customer is trying to access someone else's dividend
    if current_user.get("role") == "customer":
        if dividend.customer_id != current_user.get("customer_id"):
            raise HTTPException(
                status_code=403,
                detail="You can only access your own dividends"
            )
    
    return dividend


# UPDATE DIVIDEND
@router.put("/{dividend_id}")
def update_dividend(
    dividend_id: int,
    dividend: schemas.DividendCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Update dividend record"""
    return crud.update_dividend(
        db,
        dividend_id,
        dividend
    )


# DELETE DIVIDEND
@router.delete("/{dividend_id}")
def delete_dividend(
    dividend_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Delete a dividend record"""
    return crud.delete_dividend(
        db,
        dividend_id
    )