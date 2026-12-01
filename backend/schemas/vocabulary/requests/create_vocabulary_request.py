
from pydantic import BaseModel, Field


class CreateVocabularyRequest(BaseModel):
    word: str = Field(min_length=1, max_length=100)
    translation: str = Field(min_length=1, max_length=200)

    part_of_speech: str | None = None
    article: str | None = None
    plural: str | None = None
    past_tense: str | None = None
    past_participle: str | None = None
    example_sentence: str | None = None
    example_translation: str | None = None

    level: str = "A2"
