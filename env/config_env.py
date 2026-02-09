import os
from dotenv import load_dotenv
load_dotenv()

def config(id):
    return os.getenv(id)