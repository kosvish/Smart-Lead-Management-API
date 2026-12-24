from sqlalchemy.orm import Mapped, relationship, mapped_column
from database import Base


class Company(Base):
    __tablename__ = 'companies'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    industry: Mapped[str | None] = mapped_column()
    leads = relationship('Lead', back_populates='company')