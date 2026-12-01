from fastapi import APIRouter, Depends, HTTPException
from supabase import create_client, Client
import streamlit as st

from backend.dependencies import get_vocabulary_repository

from backend.queries.vocabulary import (
    GetVocabularyListQuery,
    GetVocabularyListHandler,
    GetVocabularyDetailQuery,
    GetVocabularyDetailHandler
)

from backend.commands.vocabulary import (
    CreateVocabularyCommand,
    CreateVocabularyHandler,
    UpdateVocabularyCommand,
    UpdateVocabularyHandler,
    DeleteVocabularyCommand,
    DeleteVocabularyHandler
)

from backend.repositories import VocabularyRepository

from backend.schemas.common import ApiResponse

from backend.schemas.vocabulary.requests import (
    CreateVocabularyRequest,
    UpdateVocabularyRequest
)

from backend.schemas.vocabulary.responses import (
    GetVocabularyListResponse,
    GetVocabularyDetailResponse,
    CreateVocabularyResponse,
    UpdateVocabularyResponse
)


router = APIRouter(
    prefix="/api/vocabulary",
    tags=["Vocabulary"]
)


@router.get("/", response_model=ApiResponse[GetVocabularyListResponse])
def get_vocabulary_list(
    level: str | None = None,
    search: str | None = None,
    repository: VocabularyRepository = Depends(get_vocabulary_repository)
):
    handler = GetVocabularyListHandler(repository)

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
    repository: VocabularyRepository = Depends(get_vocabulary_repository)
):
    handler = GetVocabularyDetailHandler(repository)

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
    repository: VocabularyRepository = Depends(get_vocabulary_repository)
):
    handler = CreateVocabularyHandler(repository)

    command = CreateVocabularyCommand(**request.model_dump())

    result = handler.handle(command)

    return ApiResponse(
        success=True,
        message="Vocabulary created successfully.",
        data=CreateVocabularyResponse(**result)
    )

@router.patch(
    "/{word_id}",
    response_model=ApiResponse[UpdateVocabularyResponse]
)
def update_vocabulary(
    word_id: str,
    request: UpdateVocabularyRequest,
    repository: VocabularyRepository = Depends(get_vocabulary_repository)
):
    handler = UpdateVocabularyHandler(repository)

    command = UpdateVocabularyCommand(
        word_id=word_id,
        **request.model_dump(exclude_unset=True)
    )

    result = handler.handle(command)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Vocabulary not found."
        )

    return ApiResponse(
        success=True,
        message="Vocabulary updated successfully.",
        data=UpdateVocabularyResponse(**result)
    )

@router.delete(
    "/{word_id}",
    response_model=ApiResponse[None]
)
def delete_vocabulary(
    word_id: str,
    repository: VocabularyRepository = Depends(get_vocabulary_repository)
):
    handler = DeleteVocabularyHandler(repository)

    command = DeleteVocabularyCommand(word_id=word_id)

    result = handler.handle(command)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Vocabulary not found."
        )

    return ApiResponse(
        success=True,
        message="Vocabulary deleted successfully.",
        data=None
    )