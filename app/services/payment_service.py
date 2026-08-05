import json

from app.repositories.payment_repo import PaymentRepository
from app.services.stripe_service import StripeServices


class PaymentService:

    def __init__(self, payment_repository: PaymentRepository, stripe_service: StripeServices):
        self.payment_repository = payment_repository
        self.stripe_service = stripe_service

    async def process_payment(self, order_id: str, amount: int, idempotency_key: str):
        stripe_result = (await self.stripe_service.create_payment(amount=amount, idempotency_key=idempotency_key))
        payment = (self.payment_repository.create(order_id=order_id, amount=amount,
                                                  stripe_payment_id=(stripe_result["stripe_payment_id"])))
        return {
            "payment_id": payment.id,
            "order_id": payment.order_id,
            "amount": payment.amount,
            "stripe_payment_id": (payment.stripe_payment_id),
            "status": "SUCCESS"
        }
