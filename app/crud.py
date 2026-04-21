from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Urls
from app.schemas import CreatShortUrl
from app.service import check_doubles, random_generate


async def create_link(
    obj_in: CreatShortUrl,
    session: AsyncSession,
) -> Urls:
    """Создаем короткую ссылку в БД."""
    obj_in_data = obj_in.model_dump()
    while True:
        random_id = random_generate()
        is_double = await check_doubles(random_id=random_id, session=session)
        if not is_double:
            obj_in_data['user_link'] = str(obj_in_data['user_link'])
            obj_in_data['random_id'] = random_id
            break

    obj_db = Urls(**obj_in_data)
    session.add(obj_db)
    await session.commit()
    await session.refresh(obj_db)
    return obj_db


async def get_url(
    random_id: str,
    session: AsyncSession
) -> Urls | None:
    """Ищет полную ссылку по короткому коду."""
    result = await session.execute(
        select(Urls).where(Urls.random_id == random_id))
    return result.scalars().first()
