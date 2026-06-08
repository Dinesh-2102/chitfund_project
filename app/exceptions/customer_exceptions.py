from fastapi import HTTPException


def customer_not_found():
    raise HTTPException(
        status_code=404,
        detail="Customer not found"
    )


def customer_already_exists():
    raise HTTPException(
        status_code=400,
        detail="Customer already exists"
    )