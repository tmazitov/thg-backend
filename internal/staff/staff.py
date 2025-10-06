from internal.storage.storage import Storage
from config.config import Config

class Staff:
    def __init__(self, config: Config):
        self.config = config
        self.storage = Storage(config.database_url)

    def name():
        return "Staff Test Name"