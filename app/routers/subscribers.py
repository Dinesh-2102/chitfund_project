from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import schemas
from ..crud import subscribers as crud
from ..security import get_current_user, admin_only


router = APIRouter(
    prefix="/subscribers",
    tags=["Subscribers"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# CREATE SUBSCRIBER
@router.post("/")
def create_subscriber(
    subscriber: schemas.SubscriberCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Add subscriber to a chit"""
    return crud.create_subscriber(
        db,
        subscriber
    )


# GET ALL SUBSCRIBERS
@router.get("/")
def get_subscribers(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See all subscribers
    Customer: See only their own subscriptions
    """
    if current_user.get("role") == "admin":
        # Admin sees all subscribers
        return crud.get_subscribers(db)
    else:
        # Customer sees only their own subscriptions
        customer_id = current_user.get("customer_id")
        return crud.get_subscribers(db, customer_id=customer_id)


# GET SINGLE SUBSCRIBER
@router.get("/{subscriber_id}")
def get_subscriber(
    subscriber_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See any subscriber record
    Customer: See only their own subscription records
    """
    subscriber = crud.get_subscriber(db, subscriber_id)
    
    if not subscriber:
        raise HTTPException(status_code=404, detail="Subscriber not found")
    
    # Check if customer is trying to access someone else's subscription
    if current_user.get("role") == "customer":
        if subscriber.customer_id != current_user.get("customer_id"):
            raise HTTPException(
                status_code=403,
                detail="You can only access your own subscriptions"
            )
    
    return subscriber


# UPDATE SUBSCRIBER
@router.put("/{subscriber_id}")
def update_subscriber(
    subscriber_id: int,
    subscriber: schemas.SubscriberCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Update subscriber information"""
    return crud.update_subscriber(
        db,
        subscriber_id,
        subscriber
    )


# DELETE SUBSCRIBER
@router.delete("/{subscriber_id}")
def delete_subscriber(
    subscriber_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Remove subscriber from chit"""
    return crud.delete_subscriber(
        db,
        subscriber_id
    )