from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine

DATABASE_URL='mysql+pymysql://root:@localhost:3306/payments_db'
db_engine=create_engine(DATABASE_URL)
Session=sessionmaker(bind=db_engine, expire_on_commit=False)
Base=declarative_base()
