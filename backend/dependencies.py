from fastapi import Depends
from supabase import Client, create_client
import streamlit as st

from backend.repositories import VocabularyRepository


def get_supabase_client() -> Client:
    return create_client(
        st.secrets["supabase"]["url"],
        st.secrets["supabase"]["key"]
    )


def get_vocabulary_repository(
    supabase: Client = Depends(get_supabase_client)
) -> VocabularyRepository:

    return VocabularyRepository(supabase)