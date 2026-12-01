from backend.commands.vocabulary.update_vocabulary_command import (
    UpdateVocabularyCommand
)
from backend.repositories.vocabulary_repository import VocabularyRepository


class UpdateVocabularyHandler:
    def __init__(self, repository: VocabularyRepository):
        self.repository = repository

    def handle(self, command: UpdateVocabularyCommand):
        update_data = command.model_dump(
            exclude={"word_id"},
            exclude_unset=True
        )

        return self.repository.update_vocabulary(
            word_id=command.word_id,
            vocabulary_data=update_data
        )