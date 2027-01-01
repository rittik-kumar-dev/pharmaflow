# app/models/purchase_item.py
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import CheckConstraint, Computed, ForeignKey, Integer, Numeric, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base

if TYPE_CHECKING:
    from app.models.batch import Batch
    from app.models.purchase import Purchase


class PurchaseItem(Base):
    __tablename__ = "purchase_items"
    __table_args__ = (
        UniqueConstraint("purchase_id", "batch_id", name="uq_purchase_items_purchase_batch"),
        CheckConstraint("quantity > 0", name="ck_purchase_items_quantity_positive"),
        CheckConstraint("unit_cost > 0", name="ck_purchase_items_unit_cost_positive"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    purchase_id: Mapped[int] = mapped_column(
        ForeignKey("purchases.id", ondelete="RESTRICT"),
        nullable=False,
    )
    batch_id: Mapped[int] = mapped_column(
        ForeignKey("batches.id", ondelete="RESTRICT"),
        nullable=False,
    )
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    unit_cost: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    subtotal: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        Computed("quantity * unit_cost", persisted=True),
        nullable=False,
    )

    purchase: Mapped["Purchase"] = relationship()
    batch: Mapped["Batch"] = relationship()
