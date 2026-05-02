from pydantic import BaseModel

class PayrollCreate(BaseModel):
    user_id: int
    base_salary: float
    bonus: float = 0
    deductions: float = 0