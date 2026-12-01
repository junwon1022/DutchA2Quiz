from pydantic import BaseModel


class UpdateDeckCommand(BaseModel):
    deck_id: str
    name: str | None = None
    description: str | None = None