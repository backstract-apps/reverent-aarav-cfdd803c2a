from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL


DATABASE_URL = URL.create(

    drivername='postgresql+psycopg2',

    username='dc_dev_db_user',
    password='Xk9!f2hQ8vR7bN3wZp6mLsY1',
    host='dc-dev-db.cx4u8y88mv47.ap-south-1.rds.amazonaws.com',
    port=5432,
    database='dc_dev_db'
)
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()