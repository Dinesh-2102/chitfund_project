from .. import models


def create_subscriber(db, subscriber):

    db_subscriber = models.ChitSubscriber(
        **subscriber.dict()
    )

    db.add(db_subscriber)
    db.commit()
    db.refresh(db_subscriber)

    return db_subscriber


def get_subscribers(db, customer_id: int = None):
    """
    Get all subscribers if customer_id is None (admin access).
    Get specific customer's subscriptions if customer_id is provided (customer access).
    """
    query = db.query(models.ChitSubscriber)
    
    if customer_id is not None:
        query = query.filter(models.ChitSubscriber.customer_id == customer_id)
    
    return query.all()


def get_subscriber(db, subscriber_id):

    return db.query(
        models.ChitSubscriber
    ).filter(
        models.ChitSubscriber.id == subscriber_id
    ).first()


def update_subscriber(
    db,
    subscriber_id,
    subscriber_data
):

    subscriber = db.query(
        models.ChitSubscriber
    ).filter(
        models.ChitSubscriber.id == subscriber_id
    ).first()

    subscriber.chit_id = subscriber_data.chit_id
    subscriber.customer_id = subscriber_data.customer_id
    subscriber.ticket_num = subscriber_data.ticket_num

    db.commit()
    db.refresh(subscriber)

    return subscriber


def delete_subscriber(db, subscriber_id):

    subscriber = db.query(
        models.ChitSubscriber
    ).filter(
        models.ChitSubscriber.id == subscriber_id
    ).first()

    db.delete(subscriber)
    db.commit()

    return {
        "message": "Subscriber deleted"
    }