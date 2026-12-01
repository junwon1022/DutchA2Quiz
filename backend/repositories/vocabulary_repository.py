from supabase import Client

class VocabularyRepository:

    def __init__(self, supabase: Client):
        self.supabase = supabase

    def get_vocabulary_list(
        self,
        level: str | None = None,
        search: str | None = None
    ) -> list[dict]:

        query = self.supabase.table("vocabulary").select("*")

        if level:
            query = query.eq("level", level)

        if search:
            query = query.ilike("word", f"%{search}%")

        response = query.order("word").execute()

        return response.data

    def get_vocabulary_detail(self, word_id: str) -> dict | None:
        response = (
            self.supabase
            .table("vocabulary")
            .select("*")
            .eq("id", word_id)
            .limit(1)
            .execute()
        )

        if not response.data:
            return None

        return response.data[0]


    def create_vocabulary(
        self,
        vocabulary_data: dict
    ) -> dict:
        response = (
            self.supabase
            .table("vocabulary")
            .insert(vocabulary_data)
            .execute()
        )

        return response.data[0]

    def update_vocabulary(
        self,
        word_id: str,
        vocabulary_data: dict
    ) -> dict | None:
        response = (
            self.supabase
            .table("vocabulary")
            .update(vocabulary_data)
            .eq("id", word_id)
            .execute()
        )

        if not response.data:
            return None

        return response.data[0]

    def delete_vocabulary(self, word_id: str) -> bool:
        response = (
            self.supabase
            .table("vocabulary")
            .delete()
            .eq("id", word_id)
            .execute()
        )

        return bool(response.data)