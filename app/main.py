from fastapi import FastAPI

from .database import engine, Base

from .routers import (
    admin,
    customers,
    chits,
    subscribers,
    payments,
    auctions,
    dividends,
    auth
)
from . import models
from app.routers import auth


# CREATE DATABASE TABLES
Base.metadata.create_all(bind=engine)


# FASTAPI APP
app = FastAPI(
    title="Chit Fund Management API",
    version="1.0.0",
    description="API for managing chit funds"
)


# INCLUDE ROUTERS
app.include_router(admin.router)
app.include_router(customers.router)
app.include_router(chits.router)
app.include_router(subscribers.router)
app.include_router(payments.router)
app.include_router(auctions.router)
app.include_router(dividends.router)
app.include_router(auth.router)

# HOME ROUTE
@app.get("/")
def home():
    return {
        "message": "Chit Fund API Running Successfully"
    }