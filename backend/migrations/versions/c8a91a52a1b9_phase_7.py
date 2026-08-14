"""Phase 7 Intervention table

Revision ID: c8a91a52a1b9
Revises: 52a1b9c8d7e6
Create Date: 2024-05-21 13:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'c8a91a52a1b9'
down_revision = '52a1b9c8d7e6'
branch_labels = None
depends_on = None

def upgrade() -> None:
    # Interventions
    op.create_table('interventions',
        sa.Column('booking_job_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('type', sa.Enum('CAPTCHA', 'EMAIL_VERIFICATION', 'OTP', 'MFA', 'PAYMENT', 'IDENTITY_VERIFICATION', 'MANUAL_VERIFICATION', name='interventiontype'), nullable=False),
        sa.Column('status', sa.Enum('PENDING', 'IN_PROGRESS', 'COMPLETED', 'EXPIRED', 'CANCELLED', name='interventionstatus'), nullable=False),
        sa.Column('metadata_payload', sa.JSON(), nullable=True),
        sa.Column('solution_payload', sa.JSON(), nullable=True),
        sa.Column('expires_at', sa.DateTime(), nullable=False),
        sa.Column('solved_at', sa.DateTime(), nullable=True),
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['booking_job_id'], ['booking_jobs.id'], ),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    op.drop_table('interventions')
    op.execute('DROP TYPE interventiontype;')
    op.execute('DROP TYPE interventionstatus;')
