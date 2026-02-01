import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Absolute path to this file's directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Absolute path to blog.db (inside blog folder)
DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'blog.db')}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)
def get_db():
    db=SessionLocal()
    try: 
        yield db
    finally:
        db.close()

Base = declarative_base()
