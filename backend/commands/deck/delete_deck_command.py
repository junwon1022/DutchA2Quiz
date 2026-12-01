from pydantic import BaseModel


class DeleteDeckCommand(BaseModel):
    deck_id: str