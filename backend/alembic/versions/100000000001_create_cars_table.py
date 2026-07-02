"""create_cars_table

Revision ID: 100000000001
Revises: 
Create Date: 2026-07-02 08:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '100000000001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    # Create cars table
    op.create_table(
        'cars',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('make', sa.String(length=100), nullable=False),
        sa.Column('model', sa.String(length=100), nullable=False),
        sa.Column('variant', sa.String(length=100), nullable=False),
        sa.Column('body_type', sa.String(length=50), nullable=False),
        sa.Column('fuel_type', sa.String(length=50), nullable=False),
        sa.Column('transmission', sa.String(length=50), nullable=False),
        sa.Column('price', sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column('engine_cc', sa.Integer(), nullable=False),
        sa.Column('power_bhp', sa.Numeric(precision=6, scale=2), nullable=False),
        sa.Column('torque_nm', sa.Numeric(precision=6, scale=2), nullable=False),
        sa.Column('mileage_kmpl', sa.Numeric(precision=5, scale=2), nullable=False),
        sa.Column('safety_rating', sa.Integer(), nullable=False),
        sa.Column('maintenance_score', sa.Integer(), nullable=False),
        sa.Column('boot_space', sa.Integer(), nullable=False),
        sa.Column('seating_capacity', sa.Integer(), nullable=False),
        sa.Column('ground_clearance', sa.Integer(), nullable=False),
        sa.Column('review_summary', sa.Text(), nullable=False),
        sa.Column('pros', sa.Text(), nullable=False),
        sa.Column('cons', sa.Text(), nullable=False),
        sa.Column('ownership_notes', sa.Text(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('make', 'model', 'variant', name='uq_cars_make_model_variant')
    )
    
    # Create indexes for filtering/sorting performance
    op.create_index('idx_cars_price', 'cars', ['price'], unique=False)
    op.create_index('idx_cars_fuel_type', 'cars', ['fuel_type'], unique=False)
    op.create_index('idx_cars_body_type', 'cars', ['body_type'], unique=False)
    op.create_index('idx_cars_transmission', 'cars', ['transmission'], unique=False)
    op.create_index('idx_cars_safety_rating', 'cars', ['safety_rating'], unique=False)

def downgrade() -> None:
    # Drop indexes
    op.drop_index('idx_cars_safety_rating', table_name='cars')
    op.drop_index('idx_cars_transmission', table_name='cars')
    op.drop_index('idx_cars_body_type', table_name='cars')
    op.drop_index('idx_cars_fuel_type', table_name='cars')
    op.drop_index('idx_cars_price', table_name='cars')
    # Drop table
    op.drop_table('cars')
