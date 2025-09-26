from .user_storage_section import UserStorageSection
from sqlmodel import Session, create_engine

class Storage:
    def __init__(self, conn_url:str):
        self.conn_url = conn_url
        self.engine = create_engine(self.conn_url, echo=True)
        self.user = UserStorageSection(self.provider)

    def provider(self):
        with Session(self.engine) as session:
            yield session