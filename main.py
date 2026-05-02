from fastapi import FastAPI
from routes import user
from routes import payroll
from database import engine, Base
import models

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Finance System Running"}

app.include_router(user.router)

app.include_router(payroll.router)
