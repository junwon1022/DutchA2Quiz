from pydantic import BaseModel


class GetDeckWordsQuery(BaseModel):
    deck_id: str