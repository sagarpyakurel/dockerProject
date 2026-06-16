

from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os


app = FastAPI()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)


@app.get("/")
def home():
    return {"message": "Docker + DevOps Project Running!"}

@app.get("/db-check")
def db_check():
	try:
		with engine.connect() as conn:
			result = conn.execute(text("select 1")).fetchall()
			return {"db_status": "connected", "result": [list(row) for row in result]}
	except Exception as e:
			return {"db_status": "error", "details": str(e)}

