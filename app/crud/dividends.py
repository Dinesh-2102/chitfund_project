from .. import models


def create_dividend(db, dividend):

    db_dividend = models.ChitDividend(
        **dividend.dict()
    )

    db.add(db_dividend)
    db.commit()
    db.refresh(db_dividend)

    return db_dividend


def get_dividends(db, customer_id: int = None):
    """
    Get all dividends if customer_id is None (admin access).
    Get dividends for specific customer if customer_id is provided (customer access).
    """
    query = db.query(models.ChitDividend)
    
    if customer_id is not None:
        query = query.filter(models.ChitDividend.customer_id == customer_id)
    
    return query.all()


def get_dividend(db, dividend_id):

    return db.query(
        models.ChitDividend
    ).filter(
        models.ChitDividend.id == dividend_id
    ).first()

def update_dividend(
    db,
    dividend_id,
    dividend_data
):

    dividend = db.query(
        models.ChitDividend
    ).filter(
        models.ChitDividend.id == dividend_id
    ).first()

    dividend.auction_id = dividend_data.auction_id
    dividend.customer_id = dividend_data.customer_id
    dividend.div_amount = dividend_data.div_amount

    db.commit()
    db.refresh(dividend)

    return dividend


def delete_dividend(db, dividend_id):

    dividend = db.query(
        models.ChitDividend
    ).filter(
        models.ChitDividend.id == dividend_id
    ).first()

    db.delete(dividend)
    db.commit()

    return {
        "message": "Dividend deleted"
    }