from sqlalchemy import String
from app.models.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class IdempotencyKey(Base):
    __tablename__ = "idempotency_keys"

    key: Mapped[str] = mapped_column(String(255),primary_key=True)
    status: Mapped[str]
    response_body: Mapped[str|None]
    response_code: Mapped[int|None]
