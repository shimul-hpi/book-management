from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "mysql+pymysql://root:root@127.0.0.1:3307/shimul_db"
engine = create_engine(DATABASE_URL)
try:
    with engine.connect() as connection:
        print("Local MySQL Connected!")

except Exception as e:
    print("Connection Error:", e)

LocalSession = sessionmaker(autoflush=False, autocommit=False, bind=engine)
Base = declarative_base()



