from sqlmodel import SQLModel, Field, Session, create_engine, select

# --- Define a model ---
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    age: int