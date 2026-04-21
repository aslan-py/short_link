from pydantic import BaseModel, Field, HttpUrl, computed_field

from .constants import NEW_URL


class CreatShortUrl(BaseModel):
    user_link: HttpUrl


class ShowShortLink(BaseModel):
    random_id: str = Field(exclude=True)

    @computed_field
    def short_link_baby(self) -> str:
        return f'{NEW_URL}{self.random_id}'

    model_config = {'from_attributes': True}
