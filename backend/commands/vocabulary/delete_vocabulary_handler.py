from backend.commands.vocabulary.delete_vocabulary_command import (
    DeleteVocabularyCommand
)
from backend.repositories.vocabulary_repository import VocabularyRepository


class DeleteVocabularyHandler:
    def __init__(self, repository: VocabularyRepository):
        self.repository = repository

    def handle(self, command: DeleteVocabularyCommand) -> bool:
        return self.repository.delete_vocabulary(
            word_id=command.word_id
        )