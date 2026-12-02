from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
from datetime import datetime
import uuid
from sqlalchemy import create_engine, Column, String, Integer, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from fastapi.middleware.cors import CORSMiddleware
from pydantic import field_validator
import re


DATABASE_URL='mysql+pymysql://root:@localhost:3306/payments_db'
db_engine=create_engine(DATABASE_URL)
Session=sessionmaker(bind=db_engine, expire_on_commit=False)
Base=declarative_base()

app=FastAPI(title='Payments API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

class PaymentDB(Base):
    __tablename__='payments'
    id=Column(String(36), primary_key=True)
    amount=Column(Integer)
    currency=Column(String(10), default='AOA')
    phone=Column(String(20))
    reference=Column(String(100))
    status=Column(String(20), default='pending')
    created_at=Column(DateTime, default=datetime.now)

with db_engine.begin() as conn:
    Base.metadata.create_all(bind=conn)


class PaymentCreate(BaseModel):
    amount: int
    currency: str='AOA'
    phone: str
    reference: str

    @field_validator('phone')
    @classmethod
    def validar_telefone_angolano(cls, v):
        #tira espaços e +
        v=v.replace(" ", " ").replace("+244", "").replace("244", "", 1) if v.startswith("+244") else v.replace(" ", "")
        #tem de ter 9 digitos e começar com 9
        if not re.match(r'^9\d{8}$', v):
            raise ValueError('Telefone inválido. Usa formato 9XXXXXXXX, ex: 930890708')
        #prefixos válidos em Angola: 91, 92, 93, 94, 95, 97, 99
        if v[:2] not in ['91', '92', '93', '94', '95', '97', '99']:
            raise ValueError('Prefixo inválido. Tem de começar com 91, 92, 93, 94, 95, 97 ou 99')
        return v

    @field_validator('amount')
    @classmethod
    def validar_amount(cls, v):
        if v<=0:
            raise ValueError('Valor tem de ser maior que 0')
        return v

@app.get("/")
def home():
    return {"message": "Payments API a funcionar"}

@app.post("/payments/initiate")
def initiate_payment(data: PaymentCreate):
    
    db=Session()
    payment_id=str(uuid.uuid4())[:8]

    payment=PaymentDB(
            id=payment_id,
            amount=data.amount,
            currency=data.currency,
            phone=data.phone,
            reference=data.reference,
            status='pending'
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    db.close()

    return {
        'id':payment.id,
        'payment_id':payment.id,
        'amount':data.amount,
        'currency':data.currency,
        'phone':data.phone,
        'reference':data.reference,
        'status':payment.status,
        'message':'Payment initiate',
        'created_at':str(datetime.now())
    }


@app.get('/payments/{payment_id}')
def get_payment(payment_id: str):
    db=Session()
    payment=db.query(PaymentDB).filter(PaymentDB.id==payment_id).first()
    db.close()
    if not payment:
        return {"detail": "Pagamento não encontrado"}
    return {
        'id':payment_id,
        'amount':payment.amount,
        'currency':payment.currency,
        'phone':payment.phone,
        'reference':payment.reference,
        'status':payment.status
    }


class WebhookData(BaseModel):
    payment_id: str
    status: str #pay ou failed


@app.post('/payments/webhook')
def payment_webhook(data: WebhookData):
    db=Session()
    payment=db.query(PaymentDB).filter(PaymentDB.id==data.payment_id).first()
    if not payment:
        db.close()
        return {'detail': 'Pagamento não encontrado'}
    payment.status=data.status
    db.commit()
    pid=payment.id
    pst=payment.status
    db.close()
    return {'id': pid, 'satus': pst}


@app.get('/payments')
def lista_payments():
    db=Session()
    payments=db.query(PaymentDB).all()
    db.close()
    return[
        {
            'id':p.id,
            'amount':p.amount,
            'currency':p.currency,
            'phone':p.phone,
            'reference':p.reference,
            'status':p.status
        }
        for p in payments
    ]

@app.post('/payments/{payment_id}/refund')
def refund_payment(payment_id: str):
    db=Session()
    payment=db.query(PaymentDB).filter(PaymentDB.id==payment_id).first()
    if not payment:
        return {"detail": "Pagamento não encontrado"}

    if payment.status != 'paid':
        return {"detail": "Só dá para reembolsar pagamento que já foi pago"}

    payment.status='refunded'
    db.commit()
    pid=payment.id
    pst=payment.status
    db.close()
    return {'id': pid, 'status':pst}