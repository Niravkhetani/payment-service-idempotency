from app.services.stripe_service import StripeServices
from sqlalchemy.orm import Session
from app.core.db import SessionLocal
from app.repositories import PaymentRepository, IdempotencyRepository
from app.services import PaymentService, IdempotencyService, StripeServices

stripeService = StripeServices()


def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        print("Exception occurred", e)
    finally:
        db.close()


def get_stripe_service():
    stripe_obj = {}

    def get_stripe_obj():
        if not stripe_obj.get('stripe'):
            stripe_obj['stripe'] = StripeServices()
        return stripe_obj['stripe']

    return get_stripe_obj()


def get_payment_service(db: Session):
    payment_obj = {}

    def get_payment_obj():
        if not payment_obj.get('payment'):
            payment_obj['payment'] = PaymentService(db)
        return payment_obj['payment']

    return get_payment_obj()


def get_idempotency_service(db: Session) -> IdempotencyService:
    idempotency_obj = {}

    def get_payment_obj():
        if not idempotency_obj.get('idempotency'):
            idempotency_obj['idempotency'] = IdempotencyService(db)
        return idempotency_obj['idempotency']

    return get_payment_obj()
