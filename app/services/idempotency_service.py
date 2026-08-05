import json

from app.repositories.idempotency_repo import IdempotencyRepository

class IdempotencyService:

    def __init__(self,repository: IdempotencyRepository):
        self.repository = repository

    async def execute(self,key:str,request_hash:str,callback):
        reserved = self.repository.reserve_key(key,request_hash)
        if not reserved:
            existing = self.repository.get_by_key(key)
            if(existing != request_hash):
                raise ValueError("Request payload mismatch")
            if existing.status == "COMPLETED":
                return json.load(existing.response_body)
            raise ValueError("Request is currently processing")
        result = await callback()
        self.repository.mark_completed(key=key,response_body=json.dumps(result),response_code=200)
        return result