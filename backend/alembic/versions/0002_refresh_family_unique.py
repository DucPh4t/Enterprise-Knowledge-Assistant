"""One live refresh token per family."""
from alembic import op
import sqlalchemy as sa
revision='0002_refresh_family_unique'
down_revision='0001_initial_schema'
branch_labels=None
depends_on=None

def upgrade():
    op.create_index('uq_refresh_family_active','refresh_sessions',['family_id'],unique=True,postgresql_where=sa.text('revoked_at IS NULL'))

def downgrade():
    op.drop_index('uq_refresh_family_active',table_name='refresh_sessions')
