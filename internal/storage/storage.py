from .user_storage_section import UserStorageSection
from psycopg import connect

class Storage:
    def __init__(self, conn_url:str):
        self.conn_url = conn_url
        self.connect = connect(conn_url)
        self.user = UserStorageSection(self.provider)

    def provider(self):
        return self.conn.cursor()