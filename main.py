from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Alert(BaseModel):
    service:str
    error:str

@app.get("/")
def read_root():
    return {"hello" : "world"}

@app.post("/alert")
def create_alert(alert:Alert):
    return {
        "service" : "success",
        "message" : "Alert recieved successfully"
    }