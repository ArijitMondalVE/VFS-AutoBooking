"""Phases 3 and 4 initial tables

Revision ID: 52a1b9c8d7e6
Revises: b7b3d3c8a91a
Create Date: 2024-05-21 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '52a1b9c8d7e6'
down_revision = 'b7b3d3c8a91a'
branch_labels = None
depends_on = None

def upgrade() -> None:
    # Countries
    op.create_table('countries',
        sa.Column('iso_alpha3', sa.String(length=3), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('active', sa.Boolean(), nullable=False),
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_countries_iso_alpha3'), 'countries', ['iso_alpha3'], unique=True)

    # Routes
    op.create_table('routes',
        sa.Column('origin_country_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('destination_country_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('route_code', sa.String(length=50), nullable=False),
        sa.Column('active', sa.Boolean(), nullable=False),
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['destination_country_id'], ['countries.id'], ),
        sa.ForeignKeyConstraint(['origin_country_id'], ['countries.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_routes_route_code'), 'routes', ['route_code'], unique=True)

    # Visa Categories
    op.create_table('visa_categories',
        sa.Column('route_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('description', sa.String(length=1024), nullable=True),
        sa.Column('active', sa.Boolean(), nullable=False),
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.ForeignKeyConstraint(['route_id'], ['routes.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # VFS Locations
    op.create_table('vfs_locations',
        sa.Column('route_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('city', sa.String(length=255), nullable=True),
        sa.Column('address', sa.String(length=1024), nullable=True),
        sa.Column('active', sa.Boolean(), nullable=False),
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.ForeignKeyConstraint(['route_id'], ['routes.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # Applicants
    op.create_table('applicants',
        sa.Column('first_name', sa.String(length=255), nullable=False),
        sa.Column('last_name', sa.String(length=255), nullable=False),
        sa.Column('date_of_birth', sa.Date(), nullable=True),
        sa.Column('nationality', sa.String(length=3), nullable=True),
        sa.Column('passport_number', sa.String(length=50), nullable=True),
        sa.Column('passport_expiry', sa.Date(), nullable=True),
        sa.Column('email', sa.String(length=255), nullable=True),
        sa.Column('phone', sa.String(length=50), nullable=True),
        sa.Column('address', sa.String(length=1024), nullable=True),
        sa.Column('active', sa.Boolean(), nullable=False),
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )

    # Booking Groups
    op.create_table('booking_groups',
        sa.Column('applicant_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('route_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('visa_category_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('status', sa.String(length=50), nullable=False),
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['applicant_id'], ['applicants.id'], ),
        sa.ForeignKeyConstraint(['route_id'], ['routes.id'], ),
        sa.ForeignKeyConstraint(['visa_category_id'], ['visa_categories.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # Booking Jobs
    op.create_table('booking_jobs',
        sa.Column('booking_group_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('applicant_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('location_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('status', sa.Enum('DRAFT', 'IN_PROGRESS', 'SLOT_FOUND', 'MANUAL_ACTION_REQUIRED', 'BOOKING_SUCCESSFUL', 'FAILED', 'STOPPED', 'EXPIRED_CLOSED', name='bookingstatus'), nullable=False),
        sa.Column('automation_state', sa.Enum('CREATED', 'QUEUED', 'INITIALIZING', 'NAVIGATING', 'LOGIN_REQUIRED', 'CAPTCHA_REQUIRED', 'EMAIL_VERIFICATION_REQUIRED', 'APPLICANT_DETAILS', 'DOCUMENT_UPLOAD', 'APPLICATION_FORM', 'APPOINTMENT_PAGE', 'MONITORING', 'SLOT_FOUND', 'SLOT_REVALIDATION', 'SLOT_SELECTION', 'OTP_REQUIRED', 'MFA_REQUIRED', 'PAYMENT_REQUIRED', 'CONFIRMATION', 'SESSION_EXPIRED', 'COMPLETED', 'FAILED', name='automationstate'), nullable=False),
        sa.Column('monitoring_interval', sa.Integer(), nullable=False),
        sa.Column('preferred_date_from', sa.Date(), nullable=True),
        sa.Column('preferred_date_to', sa.Date(), nullable=True),
        sa.Column('preferred_time_from', sa.Time(), nullable=True),
        sa.Column('preferred_time_to', sa.Time(), nullable=True),
        sa.Column('last_checked_at', sa.DateTime(), nullable=True),
        sa.Column('next_check_at', sa.DateTime(), nullable=True),
        sa.Column('last_slot_found_at', sa.DateTime(), nullable=True),
        sa.Column('retry_count', sa.Integer(), nullable=False),
        sa.Column('error_message', sa.String(length=1024), nullable=True),
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['applicant_id'], ['applicants.id'], ),
        sa.ForeignKeyConstraint(['booking_group_id'], ['booking_groups.id'], ),
        sa.ForeignKeyConstraint(['location_id'], ['vfs_locations.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # Appointment Slots
    op.create_table('appointment_slots',
        sa.Column('booking_job_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('location_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('appointment_date', sa.Date(), nullable=False),
        sa.Column('appointment_time', sa.Time(), nullable=False),
        sa.Column('status', sa.String(length=50), nullable=False),
        sa.Column('detected_at', sa.DateTime(), nullable=False),
        sa.Column('validated_at', sa.DateTime(), nullable=True),
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.ForeignKeyConstraint(['booking_job_id'], ['booking_jobs.id'], ),
        sa.ForeignKeyConstraint(['location_id'], ['vfs_locations.id'], ),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    op.drop_table('appointment_slots')
    op.drop_table('booking_jobs')
    op.drop_table('booking_groups')
    op.drop_table('applicants')
    op.drop_table('vfs_locations')
    op.drop_table('visa_categories')
    op.drop_index(op.f('ix_routes_route_code'), table_name='routes')
    op.drop_table('routes')
    op.drop_index(op.f('ix_countries_iso_alpha3'), table_name='countries')
    op.drop_table('countries')
    op.execute('DROP TYPE bookingstatus;')
    op.execute('DROP TYPE automationstate;')
