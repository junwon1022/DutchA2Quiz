from backend.commands.decks.update_deck_command import UpdateDeckCommand
from backend.repositories.deck_repository import DeckRepository


class UpdateDeckHandler:
    def __init__(self, repository: DeckRepository):
        self.repository = repository

    def handle(self, command: UpdateDeckCommand):
        update_data = command.model_dump(
            exclude={"deck_id"},
            exclude_unset=True
        )

        return self.repository.update_deck(
            deck_id=command.deck_id,
            deck_data=update_data
        )