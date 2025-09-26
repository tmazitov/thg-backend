from fastapi import FastAPI
from .test_handler import test_handler
from utils.handler import Handler
from staff.staff import Staff

handlers: list[Handler] = [
    Handler("/test", "GET", test_handler)
]

def enable_rest_handler(app: FastAPI, staff: Staff):
    for handler in handlers:
        if handler.method == "GET":
            app.get(handler.route)(handler.handle_function)
        elif handler.method == "POST":
            app.post(handler.route)(handler.handle_function)
        elif handler.method == "PUT":
            app.put(handler.route)(handler.handle_function)
        elif handler.method == "DELETE":
            app.delete(handler.route)(handler.handle_function)
