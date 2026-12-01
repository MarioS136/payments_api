from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
from datetime import datetime
import uuid

app=FastAPI(title='Payments API')

payments_db:Dict[str, dict]={}

class PaymentCreate(BaseModel):
    amount: int
    currency: str='AOA'
    phone: str
    reference: str


@app.get("/")
def home():
    return {"message": "Payments API a funcionar"}

@app.post("/payments/initiate")
def initiate_payment(data: PaymentCreate):
    payment_id=str(uuid.uuid4())[:8]

    payment={
        'id':payment_id,
        'amount':data.amount,
        'currency':data.currency,
        'phone':data.phone,
        'reference':data.reference,
        'status':'pending',
        'created_at':str(datetime.now())
    }

    payments_db[payment_id]=payment
    return payment

@app.get('/payments/{payment_id}')
def get_payment(payment_id: str):
    if payment_id not in payments_db:
        return {"detail": "Pagamento não encontrado"}
    return payments_db[payment_id]

class WebhookData(BaseModel):
    payment_id: str
    status: str #pay ou failed

@app.post('/payments/webhook')
def payment_webhook(data: WebhookData):
    if data.payment_id not in payments_db:
        return {'detail': 'Pagamento não encontrado'}

    payments_db[data.payment_id]['status']=data.status

@app.get('/payments')
def lista_payments():
    return list(payments_db.values())

@app.post('/payments/{payment_id}/refund')
def refund_payment(payment_id: str):
    if payment_id not in payments_db:
        return {"detail": "Pagamento não encontrado"}

    payment=payments_db[payment_id]
    if payment['status'] != 'paid':
        return {"detail": "Só dá para reembolsar pagamento que já foi pago"}

    payment['status']='refunded'
    return payment