from fastapi import FastAPI
from internal.staff.staff import Staff

from internal.handlers.test_handler import UserSignUpHandler

def enable_rest_handler(app: FastAPI, staff: Staff):

    handlers: list = [
        UserSignUpHandler(route="/test",  method="GET", staff=staff),
    ]

    for handler in handlers:
        handler.register(app)