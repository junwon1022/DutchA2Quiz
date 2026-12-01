from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from supabase import Client, create_client
import streamlit as st
from backend.repositories import VocabularyRepository


security = HTTPBearer()

def get_supabase_client() -> Client:
    return create_client(
        st.secrets["supabase"]["url"],
        st.secrets["supabase"]["key"]
    )


def get_vocabulary_repository(
    supabase: Client = Depends(get_supabase_client)
) -> VocabularyRepository:

    return VocabularyRepository(supabase)

def get_authenticated_supabase_client(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    supabase: Client = Depends(get_supabase_client)
) -> Client:
    supabase.postgrest.auth(credentials.credentials)
    return supabase


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    supabase: Client = Depends(get_supabase_client)
) -> str:
    try:
        user_response = supabase.auth.get_user(credentials.credentials)

        if user_response.user is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid authentication token."
            )

        return str(user_response.user.id)

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication token."
        )