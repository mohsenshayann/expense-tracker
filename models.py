from pydantic import BaseModel
from typing import Optional

class ExpenseInput(BaseModel):
    title: str
    amount: float
    description: Optional[str] = None
    
class Expense(ExpenseInput):
    id: str
    
