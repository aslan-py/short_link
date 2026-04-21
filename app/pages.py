import base64
import io
from typing import Annotated

import qrcode
from fastapi import APIRouter, Depends, Form, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import HttpUrl
from sqlalchemy.ext.asyncio import AsyncSession

from app import NEW_URL, CreatShortUrl, create_link, get_async_session

router = APIRouter()

templates = Jinja2Templates(directory='app/templates')
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]


@router.get('/', response_class=HTMLResponse)
async def get_main_page(request: Request):
    short_url = request.session.pop('short_url', None)
    qr_code = request.session.pop('qr_code', None)

    return templates.TemplateResponse(
        request=request,
        name='index.html',
        context={
            'short_url': short_url,
            'qr_code': qr_code
        }
    )


@router.post('/shorten')
async def create_short_url(
    request: Request,
    session: SessionDep,
    user_link: HttpUrl = Form(...)
):
    obj_in = CreatShortUrl(user_link=user_link)
    new_url_obj = await create_link(obj_in=obj_in, session=session)
    full = f'{NEW_URL}{new_url_obj.random_id}'

    qr = qrcode.make(str(user_link))
    buffer = io.BytesIO()
    qr.save(buffer, format='PNG')
    qr_base = base64.b64encode(buffer.getvalue()).decode()

    request.session['short_url'] = full
    request.session['qr_code'] = f'data:image/png;base64,{qr_base}'
    return RedirectResponse(
        url='/',
        status_code=status.HTTP_303_SEE_OTHER
    )
