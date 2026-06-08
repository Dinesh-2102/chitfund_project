from fastapi import HTTPException


def subscriber_not_found():
    raise HTTPException(
        status_code=404,
        detail="Subscriber not found"
    )