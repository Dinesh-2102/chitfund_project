from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import schemas
from ..crud import payments as crud
from ..security import get_current_user, admin_only


router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# CREATE PAYMENT
@router.post("/")
def create_payment(
    payment: schemas.PaymentCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Create a new payment record"""
    return crud.create_payment(
        db,
        payment
    )


# GET ALL PAYMENTS
@router.get("/")
def get_payments(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See all payments
    Customer: See only their own payments
    """
    if current_user.get("role") == "admin":
        # Admin sees all payments
        return crud.get_payments(db)
    else:
        # Customer sees only their own payments
        customer_id = current_user.get("customer_id")
        return crud.get_payments(db, customer_id=customer_id)


# GET SINGLE PAYMENT
@router.get("/{payment_id}")
def get_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See any payment record
    Customer: See only their own payment records
    """
    payment = crud.get_payment(db, payment_id)
    
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    # Check if customer is trying to access someone else's payment
    if current_user.get("role") == "customer":
        if payment.customer_id != current_user.get("customer_id"):
            raise HTTPException(
                status_code=403,
                detail="You can only access your own payments"
            )
    
    return payment


# UPDATE PAYMENT
@router.put("/{payment_id}")
def update_payment(
    payment_id: int,
    payment: schemas.PaymentCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Update a payment record"""
    return crud.update_payment(
        db,
        payment_id,
        payment
    )


# DELETE PAYMENT
@router.delete("/{payment_id}")
def delete_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Delete a payment record"""
    return crud.delete_payment(
        db,
        payment_id
    )