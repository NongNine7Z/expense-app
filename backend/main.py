from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

expenses = [{'name':'ข้าวผัด','amount':50},{'name':'กาแฟ','amount':45}]

@app.get("/expenses")
def list_expenses():
    return expenses

@app.get("/")
def home():
    return FileResponse('frontend/index.html')