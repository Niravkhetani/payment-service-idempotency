from sqlalchemy.dialects.postgresql import insert
from app.models.idemopotency import IdempotencyKey
from sqlalchemy.orm import Session
from sqlalchemy import select


class IdempotencyRepository:
    def __init__(self,db: Session):
        self.db = db

    def reserve_key(self,key: str,request_hash:str) -> bool:
        stmt = (insert(IdempotencyKey).values(key=key,request_hash=request_hash,status="PROCESSING").on_conflict_do_nothing())
        result = self.db.execute(stmt)
        self.db.commit()
        return result.rowcount>0

    def get_by_key(self,key:str):
        stmt = select(IdempotencyKey).where(IdempotencyKey.key==key)
        return self.db.scalar(stmt)

    def mark_completed(self,key:str,response_body:str,response_code:int):
        record = self.get_by_key(key)
        record.status = "COMPLETED"
        record.response_body = response_body
        record.response_code = response_code
        self.db.commit()

    def mark_failed(self,key:str):
        record = self.get_by_key(key)
        record.status = "FAILED"
        self.db.commit()