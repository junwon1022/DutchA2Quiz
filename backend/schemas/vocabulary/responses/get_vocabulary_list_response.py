from pydantic import BaseModel


class VocabularyItemResponse(BaseModel):
    id: str
    word: str
    translation: str
    part_of_speech: str | None = None
    article: str | None = None
    plural: str | None = None
    past_tense: str | None = None
    past_participle: str | None = None
    example_sentence: str | None = None
    example_translation: str | None = None
    level: str


class GetVocabularyListResponse(BaseModel):
    items: list[VocabularyItemResponse]
    total_count: int