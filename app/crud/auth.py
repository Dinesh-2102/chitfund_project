from sqlalchemy.orm import Session

from ..models import AdminAccount, Customer
from ..security import verify_password, create_access_token


def login_user(db: Session, username: str, password: str):

    user = (
        db.query(AdminAccount)
        .filter(AdminAccount.username == username)
        .first()
    )

    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    token = create_access_token(
        data={
            "sub": user.username,
            "user_id": user.id,
            "role": user.role
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer",
        "username": user.username
    }


def customer_login(db: Session, username: str, password: str):

    customer = (
        db.query(Customer)
        .filter(Customer.username == username)
        .first()
    )

    print("USERNAME:", username)
    print("CUSTOMER:", customer)

    if not customer:
        print("CUSTOMER NOT FOUND")
        return None

    print("DB HASH:", customer.password_hash)

    if not verify_password(
        password,
        customer.password_hash
    ):
        print("PASSWORD FAILED")
        return None

    token = create_access_token(
        data={
            "sub": customer.username,
            "customer_id": customer.id,
            "role": "customer"
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }