from fastapi import FastAPI
from sqlalchemy import text
import time

from app.database import engine, Base
from app.routers import users

app = FastAPI()

MAX_RETRIES = 30      # wait up to ~60 seconds
WAIT_SECONDS = 2

@app.on_event("startup")
def on_startup():
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print("✅ Database connected")
            Base.metadata.create_all(bind=engine)
            return
        except Exception:
            print(f"⏳ Waiting for database... ({attempt}/{MAX_RETRIES})")
            time.sleep(WAIT_SECONDS)

    raise RuntimeError("❌ Database never became available")

app.include_router(users.router)
