from backend.commands.decks.delete_deck_command import DeleteDeckCommand
from backend.repositories.deck_repository import DeckRepository


class DeleteDeckHandler:
    def __init__(self, repository: DeckRepository):
        self.repository = repository

    def handle(self, command: DeleteDeckCommand) -> bool:
        return self.repository.delete_deck(
            deck_id=command.deck_id
        )