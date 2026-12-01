from pydantic import BaseModel


class GetDeckDetailQuery(BaseModel):
    deck_id: str