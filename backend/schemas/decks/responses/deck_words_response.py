from pydantic import BaseModel


class DeckWordsResponse(BaseModel):
    items: list[dict]
    total_count: int