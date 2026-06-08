from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import schemas
from ..crud import customers as crud
from ..dependencies.auth import customer_required
from ..security import get_current_user, admin_only, get_current_customer_id


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


# DATABASE SESSION
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# CREATE CUSTOMER
@router.post("/")
def create_customer(
    customer: schemas.CustomerCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Create a new customer"""
    return crud.create_customer(db, customer)


# GET ALL CUSTOMERS
@router.get("/")
def get_customers(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See all customers
    Customer: See only their own data
    """
    if current_user.get("role") == "admin":
        # Admin sees all customers
        return crud.get_customers(db)
    else:
        # Customer sees only their own data
        customer_id = current_user.get("customer_id")
        customer = crud.get_customer(db, customer_id)
        return [customer] if customer else []


# GET SINGLE CUSTOMER
@router.get("/{customer_id}")
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See any customer data
    Customer: See only their own data
    """
    # Check if customer is trying to access someone else's data
    if current_user.get("role") == "customer":
        if current_user.get("customer_id") != customer_id:
            raise HTTPException(
                status_code=403,
                detail="You can only access your own data"
            )
    
    return crud.get_customer(db, customer_id)


# UPDATE CUSTOMER
@router.put("/{customer_id}")
def update_customer(
    customer_id: int,
    customer: schemas.CustomerCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: Update any customer
    Customer: Update only their own data
    """
    # Check if customer is trying to update someone else's data
    if current_user.get("role") == "customer":
        if current_user.get("customer_id") != customer_id:
            raise HTTPException(
                status_code=403,
                detail="You can only update your own data"
            )
    
    return crud.update_customer(
        db,
        customer_id,
        customer
    )


# DELETE CUSTOMER
@router.delete("/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Delete a customer"""
    return crud.delete_customer(
        db,
        customer_id
    )

@router.get("/profile/me")
def my_profile(
    current_user=Depends(customer_required)
):
    """Get current customer's profile"""
    return current_user