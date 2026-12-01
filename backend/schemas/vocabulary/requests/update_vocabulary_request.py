from pydantic import BaseModel, Field, model_validator


class UpdateVocabularyRequest(BaseModel):
    word: str | None = Field(default=None, min_length=1, max_length=100)
    translation: str | None = Field(default=None, min_length=1, max_length=200)

    part_of_speech: str | None = None
    article: str | None = None
    plural: str | None = None
    past_tense: str | None = None
    past_participle: str | None = None
    example_sentence: str | None = None
    example_translation: str | None = None

    level: str | None = None

    @model_validator(mode="after")
    def validate_update_fields(self):
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided.")

        non_nullable_fields = {"word", "translation", "level"}

        for field in non_nullable_fields:
            if field in self.model_fields_set and getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null.")

        return self