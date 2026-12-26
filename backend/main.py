from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
import database

app = FastAPI()

@app.get("/expenses")
def list_expenses():
    result = []
    for id, name, amount in database.list_expenses():
        result.append({"id": id, "name": name, "amount": amount})
    return result

@app.get("/")
def home():
    return FileResponse('frontend/index.html')

class NewExpense(BaseModel):
    name: str
    amount: int

@app.post("/expenses")
def add_expense(expense: NewExpense):
    database.add_expense(expense.name, expense.amount)
    return {"message": "added"}

@app.delete("/expenses/{id}")
def delete_expense(id: int):
    database.delete_expense(id)
    return {"message": "deleted"}

@app.put("/expenses/{id}")
def update_expense(id: int, expense: NewExpense):
    database.update_expense(id, expense.name, expense.amount)
    return {"message": "updated"}
