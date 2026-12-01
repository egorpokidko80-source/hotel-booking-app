from pydantic_settings import BaseSettings
from pydantic import root_validator

class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: int
    DB_USER:str
    DB_PASS:str
    DB_NAME:str

    @property
    def DATABASE_URL(self) -> str:

        # : это означает что типо для подключения к юзеру(допустим) надо подключится (написать) пароль(допустим)
        # @ это означает что на логин и пароль типо вместе с ними надо подключаться именно к этому серверу DB_HOST
        # / это значит что подключаться им енно к этой базе данных /....

        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    SECRET_KEY: str
    ALGORITM: str

    class Config:
        env_file = ".env"

settings = Settings()

print(settings.DATABASE_URL)