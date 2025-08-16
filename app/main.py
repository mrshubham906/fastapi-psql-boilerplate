from fastapi import FastAPI
from app.api.v1 import auth
from app.db import session, base

app = FastAPI(title="FastAPI Auth Example")

# Include routes
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])

@app.get("/")
def root():
    return {"message": "FastAPI Auth with PostgreSQL"}
