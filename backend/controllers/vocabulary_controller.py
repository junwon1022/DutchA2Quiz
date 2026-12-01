from fastapi import APIRouter, Depends, HTTPException
from supabase import create_client, Client
import streamlit as st

from backend.queries.vocabulary import (
    GetVocabularyListQuery,
    GetVocabularyListHandler,
    GetVocabularyDetailQuery,
    GetVocabularyDetailHandler
)

from backend.commands.vocabulary import (
    CreateVocabularyCommand,
    CreateVocabularyHandler
)

from backend.repositories import VocabularyRepository

from backend.schemas.common import ApiResponse

from backend.schemas.vocabulary.requests import (
    CreateVocabularyRequest
)

from backend.schemas.vocabulary.responses import (
    GetVocabularyListResponse,
    GetVocabularyDetailResponse,
    CreateVocabularyResponse
)


router = APIRouter(
    prefix="/api/vocabulary",
    tags=["Vocabulary"]
)


def get_supabase_client() -> Client:
    return create_client(
        st.secrets["supabase"]["url"],
        st.secrets["supabase"]["key"]
    )


def get_vocabulary_list_handler(
    supabase: Client = Depends(get_supabase_client)
) -> GetVocabularyListHandler:

    repository = VocabularyRepository(supabase)

    return GetVocabularyListHandler(repository)

def get_vocabulary_detail_handler(
    supabase: Client = Depends(get_supabase_client)
) -> GetVocabularyDetailHandler:

    repository = VocabularyRepository(supabase)

    return GetVocabularyDetailHandler(repository)

def get_create_vocabulary_handler(
    supabase: Client = Depends(get_supabase_client)
) -> CreateVocabularyHandler:

    repository = VocabularyRepository(supabase)

    return CreateVocabularyHandler(repository)


@router.get("/", response_model=ApiResponse[GetVocabularyListResponse])
def get_vocabulary_list(
    level: str | None = None,
    search: str | None = None,
    handler: GetVocabularyListHandler = Depends(get_vocabulary_list_handler)
):
    query = GetVocabularyListQuery(
        level=level,
        search=search
    )

    result = handler.handle(query)

    return ApiResponse(
        success=True,
        message="Vocabulary retrieved successfully.",
        data=GetVocabularyListResponse(
            items=result,
            total_count=len(result)
        )
    )

@router.get(
    "/{word_id}",
    response_model=ApiResponse[GetVocabularyDetailResponse]
)
def get_vocabulary_detail(
    word_id: str,
    handler: GetVocabularyDetailHandler = Depends(
        get_vocabulary_detail_handler
    )
):
    query = GetVocabularyDetailQuery(word_id=word_id)

    result = handler.handle(query)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Vocabulary not found."
        )

    return ApiResponse(
        success=True,
        message="Vocabulary retrieved successfully.",
        data=GetVocabularyDetailResponse(**result)
    )

@router.post(
    "/",
    response_model=ApiResponse[CreateVocabularyResponse],
    status_code=201
)
def create_vocabulary(
    request: CreateVocabularyRequest,
    handler: CreateVocabularyHandler = Depends(
        get_create_vocabulary_handler
    )
):
    command = CreateVocabularyCommand(**request.model_dump())

    result = handler.handle(command)

    return ApiResponse(
        success=True,
        message="Vocabulary created successfully.",
        data=CreateVocabularyResponse(**result)
    )