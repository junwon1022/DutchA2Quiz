from pydantic import BaseModel
from backend.schemas.decks.responses.deck_response import DeckResponse


class GetDeckListResponse(BaseModel):
    items: list[DeckResponse]
    total_count: int