from fastapi import FastAPI
# collect the data from the .env file 
from dotenv import load_dotenv
load_dotenv(".env")
from routes import base

app = FastAPI()

app.include_router(base.base_router)


