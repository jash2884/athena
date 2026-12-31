from alembic import op
from app.db.models import Base
revision='0001_base'; down_revision=None; branch_labels=None; depends_on=None
BASE_TABLES=['instruments','historical_prices','watchlist_items','ipos','data_imports']
def upgrade(): Base.metadata.create_all(op.get_bind(),tables=[Base.metadata.tables[n] for n in BASE_TABLES])
def downgrade(): Base.metadata.drop_all(op.get_bind(),tables=[Base.metadata.tables[n] for n in reversed(BASE_TABLES)])
