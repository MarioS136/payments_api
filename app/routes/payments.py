from fastapi import APIRouter
from ..schemas import PaymentCreate, WebhookData
from ..services import criar_pagamento, atualizar_status, buscar_pagamento, listar_todos, reembolsar_pagamento

router = APIRouter()

@router.get("/")
def home():
    return {"message": "Payments API a funcionar"}


@router.post("/payments/initiate")
def initiate_payment(data: PaymentCreate):
    return criar_pagamento(data)

@router.post("/payments/webhook")
def payment_webhook(data: WebhookData):
    result=atualizar_status(data.payment_id, data.status)
    if not result:
        return {'detail': 'Pagamento não encontrado'}
    return result

@router.get("/payments")
def lista_payments():
     return listar_todos()


@router.get("/payments/{payment_id}")
def get_payment(payment_id: str):
    payment= buscar_pagamento(payment_id)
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


@router.post("/payments/{payment_id}/refund")
def refund_payment(payment_id: str):
     return reembolsar_pagamento(payment_id)