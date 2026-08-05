from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:admin@localhost/payments"

engine = create_engine(DATABASE_URL,pool_size=20,max_overflow=40)

SessionLocal = sessionmaker(bind=engine)