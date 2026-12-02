#API de pagamentos
API para simular pagamentos com FastAPI + MySQL e frontend simples em HTML/CSS/JS


##como correr
#criar venv e instalar(se vai usar ambiente virtual e recomendavél)
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

#Ligar o MySQL(xampp) e criar a base 'payments_db'

#Instalar dependências(caso não use um venv):
    pip install fastapi uvicorn sqlalchemy pymysql

#Criar .env
com o conteúdo: DATABASE_URL=mysql+pymysql://root:@localhost:3306/payments_db

##Correr o backend:
    uvicorn main:app -reload

##Abrir o frontend com Live Server no index.html

#Estrutura
- app/ - backend(routes, services, models)
- frontend/ - frontend(api.js, main.js)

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
