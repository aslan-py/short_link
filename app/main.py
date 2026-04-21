from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from app.constants import DESCRIPTION, TAG, TAG_PAGE, TITLE
from app.endpoints import router as enpoints_router
from app.pages import router as pages_router

app = FastAPI(title=TITLE, description=DESCRIPTION)

app.add_middleware(SessionMiddleware, secret_key='123')

app.include_router(enpoints_router, tags=[TAG])
app.include_router(pages_router, tags=[TAG_PAGE])
