import os
from dotenv import load_dotenv

# Load environment variables from a .env file in the current folder
load_dotenv()

def get_env_variable(key, default=None):
    """
    Reads the value of an environment variable.

    Args:
        key (str): The name of the environment variable.
        default (any): The default value to return if the environment variable is not set.

    Returns:
        str: The value of the environment variable, or the default value if not set.
    """
    return os.getenv(key, default)

class Config:
    def __init__(self):
        self.database_url = get_env_variable("DATABASE_URL")

        self.validate()

    def validate(self):
        if not self.database_url:
            raise ValueError("DATABASE_URL environment variable is not set.")