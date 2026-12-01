from pydantic import BaseModel


class DeleteVocabularyCommand(BaseModel):
    word_id: str