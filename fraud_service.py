from models import FraudAlert

def check_fraud(db, txn):
    if txn.amount > 100000:
        alert = FraudAlert(
            txn_id=txn.txn_id,
            reason="High transaction amount"
        )
        db.add(alert)
        db.commit()
        return True
    return False