# Purpose: 
# Base class with common functionality for all controllers
# Flow Role:
# Provides access to application settings
# ,Manages base directory paths,
# Generates random strings for unique filenames


from helpers.config import get_settings, Setting
import os 
import random 
import string

class BaseController:
    
    def __init__(self):

        self.app_settings = get_settings()
        
        self.base_dir = os.path.dirname( os.path.dirname(__file__) )
        self.files_dir = os.path.join(
            self.base_dir,
            "assets/files"
        )
    def generate_random_string(self, length: int=12):
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))    