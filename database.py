from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#DB_URL = "mysql+pymysql://root:Aastha%4077@localhost:3306/jobmatcherdb"
DB_URL="mysql+pymysql://root:NgxtOYvvRLRxjRtZsRfgBqQYQEoLOknW@altaria.proxy.rlwy.net:53888/railway"
engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()