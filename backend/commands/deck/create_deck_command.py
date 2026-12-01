from pydantic import BaseModel


class CreateDeckCommand(BaseModel):
    name: str
    description: str | None = None