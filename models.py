from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from database import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)


class Payroll(Base):
    __tablename__ = "payroll"

    payroll_id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    base_salary = Column(Numeric)
    bonus = Column(Numeric)
    deductions = Column(Numeric)
    tax = Column(Numeric)
    net_salary = Column(Numeric)
    status = Column(String)


class Transaction(Base):
    __tablename__ = "transactions"

    txn_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    amount = Column(Numeric)
    status = Column(String)
    txn_type = Column(String)
    reference_id = Column(String, unique=True, index=True)

class FraudAlert(Base):
    __tablename__ = "fraud_alerts"

    alert_id = Column(Integer, primary_key=True)
    txn_id = Column(Integer, ForeignKey("transactions.txn_id"))
    reason = Column(String)