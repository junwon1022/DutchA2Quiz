from backend.commands.decks.create_deck_command import CreateDeckCommand
from backend.repositories.deck_repository import DeckRepository


class CreateDeckHandler:
    def __init__(self, repository: DeckRepository):
        self.repository = repository

    def handle(
        self,
        command: CreateDeckCommand,
        user_id: str
    ):
        return self.repository.create_deck(
            user_id=user_id,
            deck_data=command.model_dump()
        )