from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base


class Lead(Base):
    __tablename__ = 'leads'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column(unique=True)
    source: Mapped[str] = mapped_column()
    status: Mapped[str] = mapped_column()