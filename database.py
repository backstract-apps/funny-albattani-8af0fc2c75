

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-99d27b17ad664c999c9dfa6d5cb36434-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwMzI5ODYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ODM1LWQxMDEtNzc5MS1iOWNiLWJiNmE0NzhlNjBmNSJdfSwicnciOnsibnMiOlsiMDE5ZDQ4MzUtZDEwMS03NzkxLWI5Y2ItYmI2YTQ3OGU2MGY1Il19fSwicmlkIjoiM2NmMGMzMTktZGQ4Yi00MDA5LWE1ZDktYTBhOTUxMzYzMThjIn0.SnWxdvwFlWLHAO4U4QSWvAmnB3WoqoooKVn_mb-2GLSJJ32O7JSLQ7ianxE1a7E1YuTezaRfDzBG2MjqggkZCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

