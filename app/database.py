from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL=os.getenv("DATABASE_URL")
db_engine=create_engine(DATABASE_URL)
Session=sessionmaker(bind=db_engine, expire_on_commit=False)
Base=declarative_base()
