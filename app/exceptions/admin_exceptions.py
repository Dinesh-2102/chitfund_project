from fastapi import HTTPException


def admin_not_found():
    raise HTTPException(
        status_code=404,
        detail="Admin not found"
    )


def email_already_exists():
    raise HTTPException(
        status_code=400,
        detail="Email already exists"
    )


def username_already_exists():
    raise HTTPException(
        status_code=400,
        detail="Username already exists"
    )