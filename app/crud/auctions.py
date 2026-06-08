from .. import models

def create_auction(db, auction):

    db_auction = models.ChitAuction(
        **auction.dict()
    )

    db.add(db_auction)
    db.commit()
    db.refresh(db_auction)

    return db_auction


def get_auctions(db, customer_id: int = None):
    """
    Get all auctions if customer_id is None (admin access).
    Get auctions where customer participated if customer_id is provided (customer access).
    """
    query = db.query(models.ChitAuction)
    
    if customer_id is not None:
        # For customers, show only auctions where they were the winner
        query = query.filter(models.ChitAuction.winner_cust_id == customer_id)
    
    return query.all()

def get_auction(db, auction_id):

    return db.query(
        models.ChitAuction
    ).filter(
        models.ChitAuction.id == auction_id
    ).first()


def update_auction(
    db,
    auction_id,
    auction_data
):

    auction = db.query(
        models.ChitAuction
    ).filter(
        models.ChitAuction.id == auction_id
    ).first()

    auction.chit_id = auction_data.chit_id
    auction.install_num = auction_data.install_num
    auction.winner_cust_id = auction_data.winner_cust_id

    db.commit()
    db.refresh(auction)

    return auction


def delete_auction(db, auction_id):

    auction = db.query(
        models.ChitAuction
    ).filter(
        models.ChitAuction.id == auction_id
    ).first()

    db.delete(auction)
    db.commit()

    return {
        "message": "Auction deleted"
    }