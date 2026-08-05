from pydantic import  BaseModel

class PaymentRequest(BaseModel):
    order_id: str
    amount: int