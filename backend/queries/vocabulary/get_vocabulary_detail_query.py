from pydantic import BaseModel


class GetVocabularyDetailQuery(BaseModel):
    word_id: str