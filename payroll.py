from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Payroll
from schemas import PayrollCreate

# ❗ REMOVE direct payment imports (we'll use event-driven)
# from services.payment_service import process_payment
# from services.fraud_service import check_fraud

from services.kafka_simulator import publish_event, consume_events
from services.event_handler import handle_event

router = APIRouter(prefix="/payroll")


# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Tax Calculation Logic
def calculate_tax(annual_income):
    if annual_income <= 250000:
        return 0
    elif annual_income <= 500000:
        return (annual_income - 250000) * 0.05
    elif annual_income <= 1000000:
        return (250000 * 0.05) + (annual_income - 500000) * 0.20
    else:
        return (250000 * 0.05) + (500000 * 0.20) + (annual_income - 1000000) * 0.30


# 🔥 EVENT-DRIVEN PAYROLL FLOW
@router.post("/run")
def run_payroll(data: PayrollCreate, db: Session = Depends(get_db)):

    # Step 1: Calculate salary
    monthly_income = data.base_salary + data.bonus - data.deductions
    annual_income = monthly_income * 12

    tax = calculate_tax(annual_income) / 12
    net_salary = monthly_income - tax

    # Step 2: Save payroll
    payroll = Payroll(
        user_id=data.user_id,
        base_salary=data.base_salary,
        bonus=data.bonus,
        deductions=data.deductions,
        tax=tax,
        net_salary=net_salary,
        status="PROCESSED"
    )

    db.add(payroll)
    db.commit()
    db.refresh(payroll)

    # Step 3: Publish event (instead of direct payment call)
    event = {
        "type": "PAYROLL_PROCESSED",
        "user_id": data.user_id,
        "amount": net_salary
    }

    publish_event(event)

    # Step 4: Consume event (simulate Kafka consumer)
    consume_events(lambda e: handle_event(db, e))

    return {
        "message": "Payroll processed via event-driven system",
        "net_salary": net_salary,
        "tax": tax
    }


# 📊 Payroll History API
@router.get("/history/{user_id}")
def get_payroll(user_id: int, db: Session = Depends(get_db)):
    return db.query(Payroll).filter(Payroll.user_id == user_id).all()