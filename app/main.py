from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from app.database import base, engine
from app.routers import health, auth, users
from app.core.exceptions import http_exception_handler, validation_exception_handler
import app.models

base.metadata.create_all(bind=engine)

app = FastAPI(title="Team Project Management API")

app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)

app.include_router(health.router)
app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def root():
    return {"message": "Server đang chạy thành công"}