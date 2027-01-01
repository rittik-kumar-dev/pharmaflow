# app/models/medicine.py
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import Boolean, CheckConstraint, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base

if TYPE_CHECKING:
    from app.models.category import Category

if TYPE_CHECKING:
    from app.models.batch import Batch


class Medicine(Base):
    __tablename__ = "medicines"
    __table_args__ = (
        UniqueConstraint(
            "name",
            "strength",
            "dosage_form",
            name="uq_medicines_name_strength_dosage_form",
        ),
        CheckConstraint("selling_price > 0", name="ck_medicines_selling_price_positive"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    generic_name: Mapped[str] = mapped_column(String(150), nullable=False)
    strength: Mapped[str] = mapped_column(String(50), nullable=False)
    dosage_form: Mapped[str] = mapped_column(String(50), nullable=False)
    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id", ondelete="RESTRICT"),
        nullable=False,
    )
    selling_price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    category: Mapped["Category"] = relationship(back_populates="medicines")
    batches: Mapped[list["Batch"]] = relationship(
    back_populates="medicine"
)