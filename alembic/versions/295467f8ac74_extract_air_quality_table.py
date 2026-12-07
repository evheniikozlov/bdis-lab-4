"""extract air quality table

Revision ID: 295467f8ac74
Revises: ec3a53e23bd6
Create Date: 2026-12-08 01:28:07.696010

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '295467f8ac74'
down_revision: Union[str, Sequence[str], None] = 'ec3a53e23bd6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

AIR_COLUMNS = {
    'carbon_monoxide': sa.Float,
    'ozone': sa.Float,
    'nitrogen_dioxide': sa.Float,
    'sulphur_dioxide': sa.Float,
    'pm2_5': sa.Float,
    'pm10': sa.Float,
    'us_epa_index': sa.Integer,
    'gb_defra_index': sa.Integer,
}


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'air_quality',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('weather_id', sa.Integer, sa.ForeignKey('weather.id'),
                  nullable=False, unique=True),
        *[sa.Column(name, type_) for name, type_ in AIR_COLUMNS.items()],
    )

    new_names = ", ".join(AIR_COLUMNS)
    old_names = ", ".join(f"air_quality_{name}" for name in AIR_COLUMNS)
    op.execute(f"""
        INSERT INTO air_quality (weather_id, {new_names})
        SELECT id, {old_names} FROM weather
    """)

    for name in AIR_COLUMNS:
        op.drop_column('weather', f'air_quality_{name}')


def downgrade() -> None:
    """Downgrade schema."""
    for name, type_ in AIR_COLUMNS.items():
        op.add_column('weather', sa.Column(f'air_quality_{name}', type_))

    assignments = ", ".join(
        f"air_quality_{name} = "
        f"(SELECT {name} FROM air_quality WHERE air_quality.weather_id = weather.id)"
        for name in AIR_COLUMNS
    )
    op.execute(f"UPDATE weather SET {assignments}")

    op.drop_table('air_quality')
