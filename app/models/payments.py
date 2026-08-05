from sqlalchemy.orm import Mapped,mapped_column
from app.models.database import Base
from sqlalchemy import Integer

class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    order_id: Mapped[str]
    amount: Mapped[float]
    stripe_payment_id: Mapped[str]