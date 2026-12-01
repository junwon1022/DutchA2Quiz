from pydantic import BaseModel


class GetVocabularyListRequest(BaseModel):
    level: str | None = None
    search: str | None = None