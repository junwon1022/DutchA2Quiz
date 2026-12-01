from pydantic import BaseModel


class UpdateVocabularyCommand(BaseModel):
    word_id: str

    word: str | None = None
    translation: str | None = None

    part_of_speech: str | None = None
    article: str | None = None
    plural: str | None = None
    past_tense: str | None = None
    past_participle: str | None = None
    example_sentence: str | None = None
    example_translation: str | None = None

    level: str | None = None