

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-026ac890cfb44feebaeea7b93b0b4cbb-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU4NjI5ODQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ3OWFlLTkxMDEtNzAyMC04NTY3LTM0ZDRiY2Q4ZDRhMSJdfSwicnciOnsibnMiOlsiMDE5ZDc5YWUtOTEwMS03MDIwLTg1NjctMzRkNGJjZDhkNGExIl19fSwicmlkIjoiMWM5MGIzYjUtMTY5ZS00ZmJiLTk5ZTctZTgzYjkwOTU4Y2Y3In0.jjd29Vt6Cks0VHriKDXvKCwqDlLk8slkkzV1LCSvF4KXtduN7o0SZSO8fI4U6nXeNsd_1ozDn_qfukXjYNVDBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

