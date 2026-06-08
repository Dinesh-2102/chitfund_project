from fastapi import HTTPException


def chit_not_found():
    raise HTTPException(
        status_code=404,
        detail="Chit not found"
    )


def chit_already_exists():
    raise HTTPException(
        status_code=400,
        detail="Chit already exists"
    )