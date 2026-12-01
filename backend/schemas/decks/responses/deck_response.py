from datetime import datetime
from pydantic import BaseModel


class DeckResponse(BaseModel):
    id: str
    user_id: str
    name: str
    description: str | None = None
    created_at: datetime
    updated_at: datetime