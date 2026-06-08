from sqlalchemy.orm import Session

from ..models import AdminAccount
from ..schemas import AdminCreate
from ..security import get_password_hash
from ..exceptions.admin_exceptions import (
    admin_not_found,
    username_already_exists,
    email_already_exists
)


def create_admin(db: Session, admin: AdminCreate):

    # Check if username already exists
    existing_username = (
        db.query(AdminAccount)
        .filter(AdminAccount.username == admin.username)
        .first()
    )
    if existing_username:
        username_already_exists()

    # Check if email already exists
    existing_email = (
        db.query(AdminAccount)
        .filter(AdminAccount.email == admin.email)
        .first()
    )
    if existing_email:
        email_already_exists()

    hashed_password = get_password_hash(admin.password)

    db_admin = AdminAccount(
        username=admin.username,
        email=admin.email,
        password_hash=hashed_password,
        role="admin"
    )

    db.add(db_admin)
    db.commit()
    db.refresh(db_admin)

    return db_admin


def get_admins(db: Session):
    return db.query(AdminAccount).all()


def get_admin(db: Session, admin_id: int):

    admin = (
        db.query(AdminAccount)
        .filter(AdminAccount.id == admin_id)
        .first()
    )

    if not admin:
        admin_not_found()

    return admin


def update_admin(
    db: Session,
    admin_id: int,
    admin_data: AdminCreate
):

    admin = get_admin(db, admin_id)

    admin.username = admin_data.username
    admin.email = admin_data.email
    admin.password_hash = get_password_hash(admin_data.password)
    admin.role = "admin"

    db.commit()
    db.refresh(admin)

    return admin


def delete_admin(
    db: Session,
    admin_id: int
):

    admin = get_admin(db, admin_id)

    db.delete(admin)
    db.commit()

    return {"message": "Admin deleted"}