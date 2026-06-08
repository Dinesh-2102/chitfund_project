from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import schemas
from ..crud import auctions as crud
from ..security import get_current_user, admin_only


router = APIRouter(
    prefix="/auctions",
    tags=["Auctions"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# CREATE AUCTION
@router.post("/")
def create_auction(
    auction: schemas.AuctionCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Create a new auction"""
    return crud.create_auction(
        db,
        auction
    )


# GET ALL AUCTIONS
@router.get("/")
def get_auctions(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See all auctions
    Customer: See only auctions they won
    """
    if current_user.get("role") == "admin":
        # Admin sees all auctions
        return crud.get_auctions(db)
    else:
        # Customer sees only their won auctions
        customer_id = current_user.get("customer_id")
        return crud.get_auctions(db, customer_id=customer_id)


# GET SINGLE AUCTION
@router.get("/{auction_id}")
def get_auction(
    auction_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Admin: See any auction
    Customer: See only auctions they won
    """
    auction = crud.get_auction(db, auction_id)
    
    if not auction:
        raise HTTPException(status_code=404, detail="Auction not found")
    
    # Check if customer is trying to access an auction they didn't win
    if current_user.get("role") == "customer":
        if auction.winner_cust_id != current_user.get("customer_id"):
            raise HTTPException(
                status_code=403,
                detail="You can only access auctions you won"
            )
    
    return auction


# UPDATE AUCTION
@router.put("/{auction_id}")
def update_auction(
    auction_id: int,
    auction: schemas.AuctionCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Update auction details"""
    return crud.update_auction(
        db,
        auction_id,
        auction
    )


# DELETE AUCTION
@router.delete("/{auction_id}")
def delete_auction(
    auction_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_only)
):
    """Admin only - Delete an auction"""
    return crud.delete_auction(
        db,
        auction_id
    )