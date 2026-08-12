import os
from dotenv import load_dotenv # lets us read variables from a .env file
from sqlalchemy import create_engine # creates the connection to the database
from sqlalchemy.orm import sessionmaker # sessionmaker = factory for DB sessions,
from sqlalchemy.ext.declarative import declarative_base #declarative_base = base class for our ORM models

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# engine manages the actual connection pool to Postgres
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False, # we control commits manually (db.commit()), not automatic per query
    autoflush=False, # don't auto-sync pending changes to DB before every query — we control when
    bind=engine) # tells the session factory which engine/connection to use

Base = declarative_base() # base class that all our SQLAlchemy models (entities) will inherit from

def get_db():
    """
    FastAPI dependency function.
    Creates a new DB session per request, gives it to the route,
    and guarantees it's closed afterward — even if an error occurs.
    """
    db = SessionLocal() # open a new session (like opening a connection from the pool)
    try:
        yield db # hand the session to the route function that uses Depends(get_db)
    finally:
        db.close() # always close the session after the request finishes (like closing a JDBC connection)


