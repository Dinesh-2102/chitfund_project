from .. import models


def create_chit(db, chit):

    db_chit = models.Chit(**chit.dict())

    db.add(db_chit)
    db.commit()
    db.refresh(db_chit)

    return db_chit


def get_chits(db):
    return db.query(models.Chit).all()


def get_chit(db, chit_id):

    return db.query(models.Chit).filter(
        models.Chit.id == chit_id
    ).first()


def update_chit(db, chit_id, chit_data):

    chit = db.query(models.Chit).filter(
        models.Chit.id == chit_id
    ).first()

    chit.chit_name = chit_data.chit_name
    chit.total_amount = chit_data.total_amount
    chit.total_months = chit_data.total_months

    db.commit()
    db.refresh(chit)

    return chit


def delete_chit(db, chit_id):

    chit = db.query(models.Chit).filter(
        models.Chit.id == chit_id
    ).first()

    db.delete(chit)
    db.commit()

    return {"message": "Chit deleted"}