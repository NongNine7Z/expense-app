from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

expenses = [{'name':'ข้าวผัด','amount':50},{'name':'กาแฟ','amount':45}]

@app.get("/expenses")
def list_expenses():
    return expenses

@app.get("/")
def home():
    return FileResponse('frontend/index.html')

class NewExpense(BaseModel):
    name: str
    amount: int

@app.post("/expenses")
def add_expense(expense: NewExpense):
    expenses.append({"name": expense.name, "amount": expense.amount})
    return {"message": "added"}