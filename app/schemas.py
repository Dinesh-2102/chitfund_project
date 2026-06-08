from pydantic import BaseModel


class AdminCreate(BaseModel):
    username: str
    email: str
    password: str
    role: str


class AdminResponse(AdminCreate):
    id: int

    class Config:
        from_attributes = True



class CustomerCreate(BaseModel):
    name: str
    phone: str
    identity_num: str
    username: str
    password: str


class CustomerResponse(CustomerCreate):
    id: int

    class Config:
        from_attributes = True



class ChitCreate(BaseModel):
    chit_name: str
    total_amount: float
    total_months: int


class ChitResponse(ChitCreate):
    id: int

    class Config:
        from_attributes = True


class SubscriberCreate(BaseModel):
    chit_id: int
    customer_id: int
    ticket_num: int


class SubscriberResponse(SubscriberCreate):
    id: int

    class Config:
        from_attributes = True


class PaymentCreate(BaseModel):
    chit_id: int
    customer_id: int
    installment_num: int


class PaymentResponse(PaymentCreate):
    id: int

    class Config:
        from_attributes = True




class AuctionCreate(BaseModel):
    chit_id: int
    install_num: int
    winner_cust_id: int


class AuctionResponse(AuctionCreate):
    id: int

    class Config:
        from_attributes = True


class DividendCreate(BaseModel):
    auction_id: int
    customer_id: int
    div_amount: float


class DividendResponse(DividendCreate):
    id: int

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    username: str
    password: str
    
class CustomerLoginRequest(BaseModel):
    username: str
    password: str