from pydantic import BaseModel


class RemoveWordFromDeckCommand(BaseModel):
    deck_id: str
    word_id: str