from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Urls(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    user_link: Mapped[str] = mapped_column(String(1200), nullable=False)
    random_id: Mapped[str] = mapped_column(
        String(50), nullable=False, unique=True)

    def __repr__(self):
        return f'Пользовательская ссылка: {self.user_link}'
