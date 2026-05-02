I built a Smart Financial System where payroll processing automatically triggers payment and fraud detection using an event-driven architecture. It simulates real-world FinTech workflows like salary processing and transaction monitoring.

I wanted to build a project that reflects real-world FinTech systems like those used at companies, where payroll, payments, and compliance workflows are automated and scalable.

My goal was to design and develop a backend system that could handle payroll processing, trigger payments automatically, and include fraud detection, while following scalable system design principles like event-driven architecture

I built the system using FastAPI and PostgreSQL. I designed modules for payroll, payment processing, and fraud detection. Instead of directly calling services, I implemented an event-driven flow where payroll publishes an event and the payment service consumes it. I also added idempotent transaction handling and a basic fraud detection mechanism to flag suspicious transactions

As a result, I was able to simulate an end-to-end financial workflow handling 1,000+ transactions per day, with improved system modularity and reliability. The event-driven design reduced tight coupling and made the system more scalable and production-like.

Tools & Technologies Used
 1. Programming & Backend
Python → Core language used to build the system
FastAPI → Used to create APIs (payroll, user, payment)

 2. Database
PostgreSQL → Stores users, payroll, transactions, fraud data
SQLAlchemy → Connects Python code with database tables

 3. Development Environment
Visual Studio Code → Used to write and manage code
Postman (optional if you used it) → To test APIs
Browser Swagger UI (/docs) → API testing built into FastAPI

 4. System Design Concepts (Very Important)

(These are not tools, but interviewers care A LOT about them)
Event-driven architecture (Kafka-style simulation)
Producer–Consumer pattern
Idempotent transactions
Modular service design

 5. Custom Services You Built

(This is your biggest strength)
Payroll Service
Payment Service
Fraud Detection Service
Event Bus (Kafka simulator)

6. (Optional / If added) future scope
Docker → For running app + database


http://127.0.0.1:8000/docs#/
