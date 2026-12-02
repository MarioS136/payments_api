#Sistema de Pagamentos-Multicaixa demo
API + Frontend para simular pagamentos com MySQL

##como correr
1. Ligar o MySQL(xampp) e criar a base 'payments_db'
2. Instalar dependências:
    pip install fastapi uvicorn sqlalchemy pymysql
3. Correr o backend:
    uvicorn main:app -reload
4. Abrir o frontend com Live Server no index.html

Endpoints:
- POST /payments/initiate - criar pagamentos
- POST /payments/webhook - atualizar status
- POST /payments/{id}/refund - reembolsar
- GET /payments - listar pagamentos

#Funcionalidades
- Criar pagamento
- Webhook para mudar status
- Reembolsar
- Filtrar por status
- Dashboard com totais
