from backend.commands.vocabulary.create_vocabulary_command import (
    CreateVocabularyCommand
)
from backend.repositories.vocabulary_repository import VocabularyRepository


class CreateVocabularyHandler:
    def __init__(self, repository: VocabularyRepository):
        self.repository = repository

    def handle(self, command: CreateVocabularyCommand):
        return self.repository.create_vocabulary(
            vocabulary_data=command.model_dump()
        )
