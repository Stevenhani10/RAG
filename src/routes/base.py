# Purpose: Welcome endpoint and API base route
from fastapi import FastAPI, APIRouter,Depends
import os
from helpers.config import get_settings, Setting



base_router=APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)


# decorator to change the behavior of the function
@base_router.get("/") 
# we will use the depends app_settings is occured correctly
# app_settings(1): Settings(2) means 1 is an object of 2 as DT
# Depends is used for anything that is shared or reusable,
async def welcome(app_settings: Setting=Depends(get_settings)):
    # app_settings=get_settings()
    app_name=app_settings.APP_NAME
    app_version=app_settings.APP_VERSION
    return {
        "app_name": app_name,
        "app_version":app_version

    } 