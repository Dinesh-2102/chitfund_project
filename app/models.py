from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from .database import Base
from .base import TimestampMixin

class AdminAccount(Base, TimestampMixin):
    __tablename__ = "admin_accounts"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(50), default="admin")


class Customer(Base, TimestampMixin):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    phone = Column(String(20))
    identity_num = Column(String(50))

    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    subscriptions = relationship("ChitSubscriber", back_populates="customer")
    payments = relationship("SubscriberPayment", back_populates="customer")


class Chit(Base, TimestampMixin):
    __tablename__ = "chits"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    chit_name = Column(String(100), nullable=False)
    total_amount = Column(Float, nullable=False)
    total_months = Column(Integer, nullable=False)

    subscribers = relationship("ChitSubscriber", back_populates="chit")
    auctions = relationship("ChitAuction", back_populates="chit")


class ChitSubscriber(Base, TimestampMixin):
    __tablename__ = "chit_subscribers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    chit_id = Column(Integer, ForeignKey("chits.id"))
    customer_id = Column(Integer, ForeignKey("customers.id"))

    ticket_num = Column(Integer)

    chit = relationship("Chit", back_populates="subscribers")
    customer = relationship("Customer", back_populates="subscriptions")


class SubscriberPayment(Base, TimestampMixin):
    __tablename__ = "subscriber_payments"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    chit_id = Column(Integer, ForeignKey("chits.id"))
    customer_id = Column(Integer, ForeignKey("customers.id"))

    installment_num = Column(Integer)

    customer = relationship("Customer", back_populates="payments")



class ChitAuction(Base, TimestampMixin):
    __tablename__ = "chit_auctions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    chit_id = Column(Integer, ForeignKey("chits.id"))
    install_num = Column(Integer)

    winner_cust_id = Column(Integer, ForeignKey("customers.id"))

    chit = relationship("Chit", back_populates="auctions")


class ChitDividend(Base, TimestampMixin):
    __tablename__ = "chit_dividends"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    auction_id = Column(Integer, ForeignKey("chit_auctions.id"))
    customer_id = Column(Integer, ForeignKey("customers.id"))

    div_amount = Column(Float)