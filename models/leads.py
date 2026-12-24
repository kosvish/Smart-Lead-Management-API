from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database.base import Base
from .company import Company


class Lead(Base):
    __tablename__ = 'leads'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column(unique=True)
    source: Mapped[str] = mapped_column()
    status: Mapped[str] = mapped_column()
    company_id: Mapped[int | None] = mapped_column(ForeignKey('companies.id', ondelete='SET NULL'), nullable=True)
    company = relationship('Company', back_populates='leads')