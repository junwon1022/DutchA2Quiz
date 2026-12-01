from pydantic import BaseModel


class AddWordToDeckCommand(BaseModel):
    deck_id: str
    word_id: str