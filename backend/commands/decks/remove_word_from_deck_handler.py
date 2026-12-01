from backend.commands.decks.remove_word_from_deck_command import (
    RemoveWordFromDeckCommand
)
from backend.repositories.deck_repository import DeckRepository


class RemoveWordFromDeckHandler:
    def __init__(self, repository: DeckRepository):
        self.repository = repository

    def handle(self, command: RemoveWordFromDeckCommand) -> bool:
        return self.repository.remove_word_from_deck(
            deck_id=command.deck_id,
            word_id=command.word_id
        )