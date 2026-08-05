from fastapi import (APIRouter,Depends,Header,HTTPException)
from sqlalchemy.orm import Session

from app.dependency import (get_db,get_payment_service,get_idempotency_service)

from app.utils.hash import generate_request_hash
from app.schemas.payment import (PaymentRequest)
from app.repositories.idempotency_repo import IdempotencyRepository


router = APIRouter(prefix="/payment",tags=["Payment/"])

@router.post("")
async def create_payment(payload:PaymentRequest,idempotency_key:str = Header(alias="Idempotency-Key"),db:Session = Depends(get_db)):
    payment_service = get_payment_service(db)
    idempotency_service = get_idempotency_service(db)
    request_hash = generate_request_hash(payload.model_dump())

    try:
        result = await idempotency_service.execute(key=idempotency_key,request_hash=request_hash,callback=lambda: payment_service.process_payment(order_id=payload.order_id,amount=payload.amount,idempotency_key=idempotency_key))
        return result
    except ValueError as e:
        raise HTTPException(status_code=409,detail=str(e))
