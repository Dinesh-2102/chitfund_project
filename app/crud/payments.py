from .. import models


def create_payment(db, payment):

    db_payment = models.SubscriberPayment(
        **payment.dict()
    )

    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)

    return db_payment


def get_payments(db, customer_id: int = None):
    """
    Get all payments if customer_id is None (admin access).
    Get specific customer's payments if customer_id is provided (customer access).
    """
    query = db.query(models.SubscriberPayment)
    
    if customer_id is not None:
        query = query.filter(models.SubscriberPayment.customer_id == customer_id)
    
    return query.all()


def get_payment(db, payment_id):

    return db.query(
        models.SubscriberPayment
    ).filter(
        models.SubscriberPayment.id == payment_id
    ).first()


def update_payment(
    db,
    payment_id,
    payment_data
):

    payment = db.query(
        models.SubscriberPayment
    ).filter(
        models.SubscriberPayment.id == payment_id
    ).first()

    payment.chit_id = payment_data.chit_id
    payment.customer_id = payment_data.customer_id
    payment.installment_num = payment_data.installment_num

    db.commit()
    db.refresh(payment)

    return payment


def delete_payment(db, payment_id):

    payment = db.query(
        models.SubscriberPayment
    ).filter(
        models.SubscriberPayment.id == payment_id
    ).first()

    db.delete(payment)
    db.commit()

    return {
        "message": "Payment deleted"
    }