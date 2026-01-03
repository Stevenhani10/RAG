from fastapi import FastAPI
from routes import base,data
from motor.motor_asyncio import AsyncIOMotorClient 
from helpers.config import get_settings

app = FastAPI()

# to make a connection to the database 
@app.on_event("startup")
async def startup_db_client():

    settings=get_settings()
    # make a mongo connection
    app.mongo_conn=AsyncIOMotorClient(settings.MONGO_URL)
    # to select the database 
    app.db_client = app.mongo_conn[settings.MONGODB_DATABASE]
  
@app.on_event("shutdown")
async def shytdown_db_client():
    app.mongo_conn.close()


app.include_router(base.base_router)
app.include_router(data.data_router)


