"""initial tables
Revision ID: 0001_init
Revises: 
Create Date: 2025-09-12 13:42:31
"""
from alembic import op
import sqlalchemy as sa

revision = '0001_init'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table('users',
        sa.Column('id', sa.String(), primary_key=True),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('email', sa.String(), nullable=False, unique=True),
        sa.Column('phone', sa.String()),
        sa.Column('photo_url', sa.String()),
        sa.Column('bio', sa.Text()),
        sa.Column('kyc_status', sa.String(), server_default='none'),
        sa.Column('trust_score', sa.Integer(), server_default='0'),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'))
    )
    op.create_table('properties',
        sa.Column('id', sa.String(), primary_key=True),
        sa.Column('user_id', sa.String(), sa.ForeignKey('users.id', ondelete='SET NULL'), nullable=True),
        sa.Column('title', sa.Text(), nullable=False),
        sa.Column('description', sa.Text()),
        sa.Column('city', sa.Text()),
        sa.Column('country', sa.Text()),
        sa.Column('latitude', sa.Float()),
        sa.Column('longitude', sa.Float()),
        sa.Column('capacity', sa.Integer()),
        sa.Column('rules', sa.Text()),
        sa.Column('amenities', sa.Text()),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'))
    )
    op.create_table('property_photos',
        sa.Column('id', sa.String(), primary_key=True),
        sa.Column('property_id', sa.String(), sa.ForeignKey('properties.id', ondelete='CASCADE')),
        sa.Column('url', sa.Text(), nullable=False),
        sa.Column('sort_order', sa.Integer()),
    )
    op.create_table('availability',
        sa.Column('id', sa.String(), primary_key=True),
        sa.Column('property_id', sa.String(), sa.ForeignKey('properties.id', ondelete='CASCADE')),
        sa.Column('start_date', sa.Date(), nullable=False),
        sa.Column('end_date', sa.Date(), nullable=False),
        sa.Column('min_nights', sa.Integer(), server_default='1'),
        sa.Column('max_nights', sa.Integer(), server_default='30'),
    )

def downgrade():
    op.drop_table('availability')
    op.drop_table('property_photos')
    op.drop_table('properties')
    op.drop_table('users')
