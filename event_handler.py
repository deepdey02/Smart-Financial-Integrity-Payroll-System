from services.payment_service import process_payment
from services.fraud_service import check_fraud

def handle_event(db, event):

    if event["type"] == "PAYROLL_PROCESSED":
        txn = process_payment(db, event["user_id"], event["amount"])
        check_fraud(db, txn)