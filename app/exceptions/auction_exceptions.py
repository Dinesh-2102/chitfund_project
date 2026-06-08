from fastapi import HTTPException


def auction_not_found():
    raise HTTPException(
        status_code=404,
        detail="Auction not found"
    )