"""add should go outside

Revision ID: 282591300f40
Revises: 295467f8ac74
Create Date: 2026-12-08 01:34:57.036325

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '282591300f40'
down_revision: Union[str, Sequence[str], None] = '295467f8ac74'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('air_quality',
                  sa.Column('should_go_outside', sa.Boolean, nullable=True))

    op.execute("""
        UPDATE air_quality
        SET should_go_outside = (pm2_5 < 35 AND us_epa_index <= 2)
    """)

    op.alter_column('air_quality', 'should_go_outside',
                    existing_type=sa.Boolean, nullable=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('air_quality', 'should_go_outside')
