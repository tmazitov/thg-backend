from fastapi import FastAPI
from internal.staff.staff import Staff
from internal.handlers.handlers import enable_rest_handler

app = FastAPI()
staff = Staff()
enable_rest_handler(app)