# this file will heps us in the data validation and settings mangement 
from pydantic_settings import BaseSettings, SettingsConfigDict
# so here in this class any chnages will happen will affect the env file 
# Purpose: Central configuration management using Pydantic settings
# Flow Role: Provides all application settings from .env file
class Setting(BaseSettings):
    APP_NAME: str
    APP_VERSION:str
    OPENAI_API_KEY:str
    FILE_ALLOWED_TYPES:list
    FILE_MAX_SIZE:int
    FILE_DEFAULT_CHUNK_SIZE: int
    MONGO_URL:str
    MONGODB_DATABASE:str

    class Config:
        env_file=".env"

def get_settings():
    # return an object from the settings class  
    return Setting()

