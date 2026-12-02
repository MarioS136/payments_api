from pydantic import BaseModel, field_validator
import re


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


class WebhookData(BaseModel):
    payment_id: str
    status: str #pay ou failed