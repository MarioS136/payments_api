import uuid
from datetime import datetime
from .database import Session
from .models import PaymentDB


def criar_pagamento(data):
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

def buscar_pagamento(payment_id: str):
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

def atualizar_status(payment_id: str, novo_status: str):
    db=Session()
    payment=db.query(PaymentDB).filter(PaymentDB.id==payment_id).first()
    if not payment:
        db.close()
        return {'detail': 'Pagamento não encontrado'}
    payment.status=novo_status
    db.commit()
    pid=payment.id
    pst=payment.status
    db.close()
    return {'id': pid, 'satus': pst}

def listar_todos():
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

def reembolsar_pagamento(payment_id: str):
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

