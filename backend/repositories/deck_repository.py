from supabase import Client


class DeckRepository:
    def __init__(self, supabase: Client):
        self.supabase = supabase

    def create_deck(
        self,
        user_id: str,
        deck_data: dict
    ) -> dict:
        response = (
            self.supabase
            .table("decks")
            .insert({
                **deck_data,
                "user_id": user_id
            })
            .execute()
        )

        return response.data[0]

    def get_deck_list(self) -> list[dict]:
        response = (
            self.supabase
            .table("decks")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )

        return response.data

    def get_deck_detail(self, deck_id: str) -> dict | None:
        response = (
            self.supabase
            .table("decks")
            .select("*")
            .eq("id", deck_id)
            .limit(1)
            .execute()
        )

        if not response.data:
            return None

        return response.data[0]

    def update_deck(
        self,
        deck_id: str,
        deck_data: dict
    ) -> dict | None:
        response = (
            self.supabase
            .table("decks")
            .update(deck_data)
            .eq("id", deck_id)
            .execute()
        )

        if not response.data:
            return None

        return response.data[0]

    def delete_deck(self, deck_id: str) -> bool:
        response = (
            self.supabase
            .table("decks")
            .delete()
            .eq("id", deck_id)
            .execute()
        )

        return bool(response.data)

    def get_deck_words(self, deck_id: str) -> list[dict]:
        link_response = (
            self.supabase.table("deck_words")
            .select("word_id")
            .eq("deck_id", deck_id)
            .execute()
        )

        word_ids = [
            item["word_id"]
            for item in link_response.data
        ]

        if not word_ids:
            return []

        vocabulary_response = (
            self.supabase.table("vocabulary")
            .select("*")
            .in_("id", word_ids)
            .execute()
        )

        vocabulary_by_id = {
            str(word["id"]): word
            for word in vocabulary_response.data
        }

        # deck_words에 저장된 순서를 유지
        return [
            vocabulary_by_id[str(word_id)]
            for word_id in word_ids
            if str(word_id) in vocabulary_by_id
        ]

    def add_word_to_deck(
            self,
            deck_id: str,
            word_id: str
    ) -> dict:
        response = (
            self.supabase.table("deck_words")
            .insert({
                "deck_id": deck_id,
                "word_id": word_id
            })
            .execute()
        )

        return response.data[0]

    def remove_word_from_deck(
            self,
            deck_id: str,
            word_id: str
    ) -> bool:
        response = (
            self.supabase.table("deck_words")
            .delete()
            .eq("deck_id", deck_id)
            .eq("word_id", word_id)
            .execute()
        )

        return bool(response.data)