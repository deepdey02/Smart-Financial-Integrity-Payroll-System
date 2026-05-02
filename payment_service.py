import uuid
from models import Transaction

def process_payment(db, user_id, amount):
    reference_id = str(uuid.uuid4())  # unique id (idempotency)

    txn = Transaction(
        user_id=user_id,
        amount=amount,
        status="SUCCESS",
        txn_type="CREDIT",
        reference_id=reference_id
    )

    db.add(txn)
    db.commit()
    db.refresh(txn)

    return txn