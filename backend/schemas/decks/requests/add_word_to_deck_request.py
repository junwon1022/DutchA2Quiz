from pydantic import BaseModel


class AddWordToDeckRequest(BaseModel):
    word_id: str