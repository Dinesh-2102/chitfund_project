from sqlalchemy.orm import Session
from ..models import Customer
from ..security import get_password_hash


def create_customer(db: Session, customer):
    db_customer = Customer(
        name=customer.name,
        phone=customer.phone,
        identity_num=customer.identity_num,
        username=customer.username,
        password_hash=get_password_hash(customer.password)
    )
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer


def get_customers(db: Session, customer_id: int = None):
    """
    Get all customers if customer_id is None (admin access).
    Get specific customer if customer_id is provided (customer access).
    """
    query = db.query(Customer)
    
    if customer_id is not None:
        query = query.filter(Customer.id == customer_id)
    
    return query.all() if customer_id is None else query.first()


def get_customer(db: Session, customer_id: int):
    return (
        db.query(Customer)
        .filter(Customer.id == customer_id)
        .first()
    )


def update_customer(
    db: Session,
    customer_id: int,
    customer
):
    db_customer = get_customer(db, customer_id)

    if not db_customer:
        return {"message": "Customer not found"}

    db_customer.name = customer.name
    db_customer.phone = customer.phone
    db_customer.identity_num = customer.identity_num
    db_customer.username = customer.username

    # DEBUG
    print("PASSWORD:", customer.password)
    print("LENGTH:", len(customer.password))

    db_customer.password_hash = get_password_hash(
        customer.password
    )

    db.commit()
    db.refresh(db_customer)

    return db_customer


def delete_customer(
    db: Session,
    customer_id: int
):
    db_customer = get_customer(db, customer_id)

    if not db_customer:
        return {"message": "Customer not found"}

    db.delete(db_customer)
    db.commit()

    return {"message": "Customer deleted"}