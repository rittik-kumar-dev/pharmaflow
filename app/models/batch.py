# app/models/batch.py
from datetime import date
from typing import TYPE_CHECKING
from sqlalchemy import CheckConstraint, Date, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base

if TYPE_CHECKING:
    from app.models.medicine import Medicine
    from app.models.sale_item import SaleItem

class Batch(Base):
    __tablename__ = "batches"
    __table_args__ = (
        UniqueConstraint("medicine_id", "batch_number", name="uq_batches_medicine_batch_number"),
        CheckConstraint("quantity_available >= 0", name="ck_batches_quantity_available_non_negative"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    medicine_id: Mapped[int] = mapped_column(
        ForeignKey("medicines.id", ondelete="RESTRICT"),
        nullable=False,
    )
    batch_number: Mapped[str] = mapped_column(String(100), nullable=False)
    expiry_date: Mapped[date] = mapped_column(Date, nullable=False)
    quantity_available: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default="0",
        nullable=False,
    )

    medicine: Mapped["Medicine"] = relationship(back_populates="batches")
    sale_items: Mapped[list["SaleItem"]] = relationship(
    back_populates="batch"
)
