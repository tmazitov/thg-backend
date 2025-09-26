class Handler:
    def __init__(self, route:str, method:str, handle_function):
        self.route = route
        self.method = method
        self.handle_function = handle_function