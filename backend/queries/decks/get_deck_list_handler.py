from backend.queries.decks.get_deck_list_query import GetDeckListQuery
from backend.repositories.deck_repository import DeckRepository


class GetDeckListHandler:
    def __init__(self, repository: DeckRepository):
        self.repository = repository

    def handle(self, query: GetDeckListQuery):
        return self.repository.get_deck_list()