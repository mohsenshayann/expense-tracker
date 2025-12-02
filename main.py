from fastapi import FastAPI, HTTPException
from models import Expense, ExpenseInput
from database import load_data, save_data
import uuid

app = FastAPI(title="Expense Tracker API")

@app.get("/")
def home():
    return{"message": "welcome to expense tracker api"}

@app.post("/expenses")
def add_expense(item: ExpenseInput):
    data = load_data()
    new_expense = Expense(id=str(uuid.uuid4()), **item.dict())
    data.append(new_expense.dict())
    save_data(data)
    return new_expense

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: str):
    data = load_data()
    new_data = [x for x in data if x["id"] != expense_id]
    
    if len(new_data) == len(data):
        raise HTTPException(status_code=404, detail="expense not found")
    
    save_data(new_data)
    return {"status": "delete"}
