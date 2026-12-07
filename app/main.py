from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, Header, HTTPException
from sqlalchemy.orm import Session
from .db import Base, engine, SessionLocal
from .models import Order
from .schemas import DemoOrderCreate
from .config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="NEXCHANGE Demo API", version="0.1.0", lifespan=lifespan)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def require_admin(x_demo_admin_key: str = Header(default="")):
    expected = __import__("os").getenv("DEMO_ADMIN_KEY", "")
    if not expected or x_demo_admin_key != expected:
        raise HTTPException(status_code=401, detail="Admin authentication required")

@app.get("/health")
def health():
    return {"status": "ok", "mode": "DEMO_ONLY"}

@app.post("/demo/orders", status_code=201)
def create_demo_order(payload: DemoOrderCreate, db: Session = Depends(get_db)):
    # Simulation only: no money, vouchers, or external provider calls.
    order = Order(
        telegram_user_id=payload.telegram_user_id,
        service=payload.service,
        side=payload.side,
        amount=payload.amount,
        status="UNDER_REVIEW",
        note="Demo order only; no payment or voucher delivery occurred."
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return {"id": order.id, "status": order.status, "mode": "DEMO_ONLY"}

@app.get("/admin/orders", dependencies=[Depends(require_admin)])
def list_orders(db: Session = Depends(get_db)):
    rows = db.query(Order).order_by(Order.id.desc()).limit(200).all()
    return [
        {"id": x.id, "user_id": x.telegram_user_id, "service": x.service,
         "side": x.side, "amount": x.amount, "status": x.status,
         "created_at": x.created_at.isoformat(), "note": x.note}
        for x in rows
    ]

@app.post("/admin/orders/{order_id}/review", dependencies=[Depends(require_admin)])
def mark_for_review(order_id: int, db: Session = Depends(get_db)):
    order = db.get(Order, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.status = "UNDER_REVIEW"
    order.note = "Manually flagged for review."
    db.commit()
    return {"id": order.id, "status": order.status}
