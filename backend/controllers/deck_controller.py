from fastapi import APIRouter, Depends, HTTPException
from supabase import Client

from backend.dependencies import (
    get_authenticated_supabase_client,
    get_current_user_id
)

from backend.repositories.deck_repository import DeckRepository

from backend.commands.decks import (
    CreateDeckCommand,
    CreateDeckHandler,
    UpdateDeckCommand,
    UpdateDeckHandler,
    DeleteDeckCommand,
    DeleteDeckHandler,
    AddWordToDeckCommand,
    AddWordToDeckHandler,
    RemoveWordFromDeckCommand,
    RemoveWordFromDeckHandler

)

from backend.queries.decks import (
    GetDeckListQuery,
    GetDeckListHandler,
    GetDeckDetailQuery,
    GetDeckDetailHandler,
    GetDeckWordsQuery,
    GetDeckWordsHandler
)

from backend.schemas.common import ApiResponse

from backend.schemas.decks import (
    CreateDeckRequest,
    UpdateDeckRequest,
    DeckResponse,
    GetDeckListResponse,
    AddWordToDeckRequest,
    DeckWordsResponse
)


router = APIRouter(
    prefix="/api/decks",
    tags=["Decks"]
)


def get_deck_repository(
    supabase: Client = Depends(get_authenticated_supabase_client)
) -> DeckRepository:
    return DeckRepository(supabase)


@router.post(
    "/",
    response_model=ApiResponse[DeckResponse],
    status_code=201
)
def create_deck(
    request: CreateDeckRequest,
    repository: DeckRepository = Depends(get_deck_repository),
    user_id: str = Depends(get_current_user_id)
):
    handler = CreateDeckHandler(repository)

    command = CreateDeckCommand(**request.model_dump())

    result = handler.handle(
        command=command,
        user_id=user_id
    )

    return ApiResponse(
        success=True,
        message="Deck created successfully.",
        data=DeckResponse(**result)
    )


@router.get(
    "/",
    response_model=ApiResponse[GetDeckListResponse]
)
def get_deck_list(
    repository: DeckRepository = Depends(get_deck_repository)
):
    handler = GetDeckListHandler(repository)

    query = GetDeckListQuery()

    result = handler.handle(query)

    return ApiResponse(
        success=True,
        message="Decks retrieved successfully.",
        data=GetDeckListResponse(
            items=result,
            total_count=len(result)
        )
    )


@router.get(
    "/{deck_id}",
    response_model=ApiResponse[DeckResponse]
)
def get_deck_detail(
    deck_id: str,
    repository: DeckRepository = Depends(get_deck_repository)
):
    handler = GetDeckDetailHandler(repository)

    query = GetDeckDetailQuery(deck_id=deck_id)

    result = handler.handle(query)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Deck not found."
        )

    return ApiResponse(
        success=True,
        message="Deck retrieved successfully.",
        data=DeckResponse(**result)
    )


@router.patch(
    "/{deck_id}",
    response_model=ApiResponse[DeckResponse]
)
def update_deck(
    deck_id: str,
    request: UpdateDeckRequest,
    repository: DeckRepository = Depends(get_deck_repository)
):
    handler = UpdateDeckHandler(repository)

    command = UpdateDeckCommand(
        deck_id=deck_id,
        **request.model_dump(exclude_unset=True)
    )

    result = handler.handle(command)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Deck not found."
        )

    return ApiResponse(
        success=True,
        message="Deck updated successfully.",
        data=DeckResponse(**result)
    )


@router.delete(
    "/{deck_id}",
    response_model=ApiResponse[None]
)
def delete_deck(
    deck_id: str,
    repository: DeckRepository = Depends(get_deck_repository)
):
    handler = DeleteDeckHandler(repository)

    command = DeleteDeckCommand(deck_id=deck_id)

    result = handler.handle(command)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Deck not found."
        )

    return ApiResponse(
        success=True,
        message="Deck deleted successfully.",
        data=None
    )

@router.get(
    "/{deck_id}/words",
    response_model=ApiResponse[DeckWordsResponse]
)
def get_deck_words(
    deck_id: str,
    repository: DeckRepository = Depends(get_deck_repository)
):
    handler = GetDeckWordsHandler(repository)

    query = GetDeckWordsQuery(
        deck_id=deck_id
    )

    result = handler.handle(query)

    return ApiResponse(
        success=True,
        message="Deck words retrieved successfully.",
        data=DeckWordsResponse(
            items=result,
            total_count=len(result)
        )
    )


@router.post(
    "/{deck_id}/words",
    response_model=ApiResponse[dict],
    status_code=201
)
def add_word_to_deck(
    deck_id: str,
    request: AddWordToDeckRequest,
    repository: DeckRepository = Depends(get_deck_repository)
):
    handler = AddWordToDeckHandler(repository)

    command = AddWordToDeckCommand(
        deck_id=deck_id,
        word_id=request.word_id
    )

    try:
        result = handler.handle(command)
    except Exception as exc:
        error_message = str(exc).lower()

        if (
            "duplicate key" in error_message
            or "unique constraint" in error_message
        ):
            raise HTTPException(
                status_code=409,
                detail="This word is already in the deck."
            )

        raise

    return ApiResponse(
        success=True,
        message="Word added to deck successfully.",
        data=result
    )


@router.delete(
    "/{deck_id}/words/{word_id}",
    response_model=ApiResponse[None]
)
def remove_word_from_deck(
    deck_id: str,
    word_id: str,
    repository: DeckRepository = Depends(get_deck_repository)
):
    handler = RemoveWordFromDeckHandler(repository)

    command = RemoveWordFromDeckCommand(
        deck_id=deck_id,
        word_id=word_id
    )

    result = handler.handle(command)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Word not found in deck."
        )

    return ApiResponse(
        success=True,
        message="Word removed from deck successfully.",
        data=None
    )