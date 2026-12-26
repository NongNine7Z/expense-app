from fastapi import FastAPI

app = FastAPI()

expenses = [{'name':'ข้าวผัด','amount':50},{'name':'กาแฟ','amount':45}]

@app.get("/expenses")
def list_expenses():
    return expenses