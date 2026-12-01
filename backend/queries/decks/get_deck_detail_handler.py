from backend.queries.decks.get_deck_detail_query import GetDeckDetailQuery
from backend.repositories.deck_repository import DeckRepository


class GetDeckDetailHandler:
    def __init__(self, repository: DeckRepository):
        self.repository = repository

    def handle(self, query: GetDeckDetailQuery):
        return self.repository.get_deck_detail(
            deck_id=query.deck_id
        )