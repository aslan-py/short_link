from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.constants import ERROR, GET_REDIRECT, MAKE_SHORT
from app.crud import create_link, get_url
from app.db import get_async_session
from app.schemas import CreatShortUrl, ShowShortLink

router = APIRouter()
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]


@router.post(
    '/',
    summary=MAKE_SHORT,
    response_model=ShowShortLink,
)
async def create_short_link(
    obj_in: CreatShortUrl,
    session: SessionDep
):
    obj = await create_link(session=session, obj_in=obj_in)
    return obj


@router.get(
    '/{random_id}',
    summary=GET_REDIRECT,
)
async def get_short_url(
    random_id: str,
    session: SessionDep
):
    db_obj = await get_url(random_id=random_id, session=session)
    if db_obj is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ERROR
        )
    return RedirectResponse(
        url=db_obj.user_link, status_code=status.HTTP_302_FOUND)
