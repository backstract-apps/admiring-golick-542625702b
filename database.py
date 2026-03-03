

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b3d9b0c8325641eb8e6b3586800e4be4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI1MzI3NjAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNiMzJmLTVmMDEtN2RlNi05NDdkLThhYWYxMTI4NGI2OCJdfSwicnciOnsibnMiOlsiMDE5Y2IzMmYtNWYwMS03ZGU2LTk0N2QtOGFhZjExMjg0YjY4Il19fSwicmlkIjoiZDg4ZTMyODYtOGVkYi00Y2ExLTg2MTEtNDlhNmUxOTkzYzU2In0.R0fJQyylKeq1uU5M-tcYKHufyc3c_oA2Wa7Bzm1TSVGx6SNm5rUarhq_ey1YcRejBA8rAJ-T0g-VzEWFMs0KDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

