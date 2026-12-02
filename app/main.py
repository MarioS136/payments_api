from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, db_engine
from .routes.payments import router

with db_engine.begin() as conn:
    Base.metadata.create_all(bind=conn)


app=FastAPI(title='Payments API')
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(router)