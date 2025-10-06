from internal.staff.staff import Staff
from utils.handler import Handler

class UserSignUpHandler(Handler):

    staff:Staff

    def __init__(self, route:str, method:str, staff: Staff):
        super().__init__(route, method)
        self.staff = Staff

    def handle_func(self):

        return {
            "self": self.staff.name()
        }

