from sqlalchemy.orm import Session
from app.models.payments import Payment

class PaymentRepository:

    def __init__(self,db: Session):
        self.db = db

    def create(self,order_id:str,amount:int,stripe_payment_id:str):
        payment = Payment(order_id=order_id,amount=amount,stripe_payment_id=stripe_payment_id)
        self.db.add(payment)
        self.db.commit()
        self.db.refresh(payment)
        return payment