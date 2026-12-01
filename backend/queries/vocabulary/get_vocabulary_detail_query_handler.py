from backend.queries.vocabulary.get_vocabulary_detail_query import (
    GetVocabularyDetailQuery
)
from backend.repositories.vocabulary_repository import VocabularyRepository


class GetVocabularyDetailHandler:

    def __init__(self, repository: VocabularyRepository):
        self.repository = repository

    def handle(self, query: GetVocabularyDetailQuery):
        return self.repository.get_vocabulary_detail(
            word_id=query.word_id
        )