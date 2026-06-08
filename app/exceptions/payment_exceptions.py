from fastapi import HTTPException


def payment_not_found():
    raise HTTPException(
        status_code=404,
        detail="Payment not found"
    )