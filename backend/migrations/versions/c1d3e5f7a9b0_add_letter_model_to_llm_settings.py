"""add letter_model to llm_settings

Revision ID: c1d3e5f7a9b0
Revises: b4c6e8a0d2f5
Create Date: 2026-12-01 16:30:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c1d3e5f7a9b0'
down_revision: Union[str, Sequence[str], None] = 'b4c6e8a0d2f5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add the cover letter model, empty: the provider's default letter model is used."""
    op.add_column('llm_settings', sa.Column('letter_model', sa.String(length=200), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('llm_settings', 'letter_model')
