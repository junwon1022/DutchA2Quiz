from pydantic import BaseModel


class GetVocabularyDetailRequest(BaseModel):
    word_id: str