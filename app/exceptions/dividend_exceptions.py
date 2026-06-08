from fastapi import HTTPException


def dividend_not_found():
    raise HTTPException(
        status_code=404,
        detail="Dividend not found"
    )