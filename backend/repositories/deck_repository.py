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