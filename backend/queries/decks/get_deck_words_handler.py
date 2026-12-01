from backend.queries.decks.get_deck_words_query import GetDeckWordsQuery
from backend.repositories.deck_repository import DeckRepository


class GetDeckWordsHandler:
    def __init__(self, repository: DeckRepository):
        self.repository = repository

    def handle(self, query: GetDeckWordsQuery):
        return self.repository.get_deck_words(
            deck_id=query.deck_id
        )