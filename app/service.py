import string
from random import choices

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Urls


async def check_doubles(
    random_id: str,
    session: AsyncSession
) -> bool:
    result = await session.execute(
        select(Urls).where(Urls.random_id == random_id))
    db_obj = result.scalars().first()
    return db_obj is not None


def random_generate(length: int = 6) -> str:
    chars: str = string.ascii_letters + string.digits
    code: str = ''.join(choices(chars, k=length))
    return code
