from fastapi import FastAPI

from bai1.database.database import Base, engine
from bai1.models.models import (Warehouse,Package,Waybill,Truck)

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "API"
    }