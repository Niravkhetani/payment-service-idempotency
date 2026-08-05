from fastapi import FastAPI
from app.api.payments import (router as payment_router)

app = FastAPI(title="Payment Service", version="1.0.0")

app.include_router(payment_router)


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }


def main():
    print("Hello from payment-service-idempotency!")


if __name__ == "__main__":
    main()
