from fastapi import FastAPI

class Handler:
    def __init__(self, route:str, method:str):
        self.route = route
        self.method = method

    def handle_func():
        pass

    def register(self, app: FastAPI):
        methods = [
            {"condition": self.method == "GET", "registerFunc": app.get},
            {"condition": self.method == "POST", "registerFunc": app.post},
            {"condition": self.method == "PUT", "registerFunc": app.put},
            {"condition": self.method == "DELETE", "registerFunc": app.delete},
        ]

        for method in methods:
            if not method["condition"]:
                continue
            method["registerFunc"](self.route)(self.handle_func)

        