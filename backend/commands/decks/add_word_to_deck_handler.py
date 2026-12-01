from backend.commands.decks.add_word_to_deck_command import (
    AddWordToDeckCommand
)
from backend.repositories.deck_repository import DeckRepository


class AddWordToDeckHandler:
    def __init__(self, repository: DeckRepository):
        self.repository = repository

    def handle(self, command: AddWordToDeckCommand):
        return self.repository.add_word_to_deck(
            deck_id=command.deck_id,
            word_id=command.word_id
        )