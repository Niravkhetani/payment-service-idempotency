import asyncio
import uuid

class StripeServices:
    async def create_payment(self, amount:int, idempotency_key:str):
        await asyncio.sleep(2)
        return {
            "stripe_payment_id": str(uuid.uuid4())
        }