from fastapi import FastAPI
from internal.staff.staff import Staff
from internal.handlers.handlers import enable_rest_handler
from config.config import Config

config = Config()
app = FastAPI()
staff = Staff(config)
enable_rest_handler(app, staff)