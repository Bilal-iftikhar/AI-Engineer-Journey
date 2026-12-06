"""add index to employees

Revision ID: 122b4527db09
Revises: 235ce5b32994
Create Date: 2026-12-01 17:37:33.357215

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '122b4527db09'
down_revision: Union[str, Sequence[str], None] = '235ce5b32994'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_index(
        "idx_employees_name",
        "employees",
        ["name"],
        unique=False
    )

def downgrade() -> None:
    op.drop_index(
        "idx_employees_name",
        table_name="employees"
    )
