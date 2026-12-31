from alembic import op
import sqlalchemy as sa
revision='0002_ipo_records'; down_revision='0001_base'; branch_labels=None; depends_on=None
def upgrade():
 op.create_table('ipo_applications',sa.Column('id',sa.Integer(),primary_key=True),sa.Column('ipo_symbol',sa.String(32),sa.ForeignKey('ipos.symbol',ondelete='CASCADE'),nullable=False),sa.Column('category',sa.String(32),nullable=False),sa.Column('lots',sa.Integer(),nullable=False),sa.Column('status',sa.String(24),nullable=False),sa.Column('notes',sa.String(500),nullable=False),sa.Column('created_at',sa.DateTime(),nullable=False)); op.create_index('ix_ipo_applications_ipo_symbol','ipo_applications',['ipo_symbol'])
 op.create_table('ipo_subscriptions',sa.Column('id',sa.Integer(),primary_key=True),sa.Column('ipo_symbol',sa.String(32),sa.ForeignKey('ipos.symbol',ondelete='CASCADE'),nullable=False),sa.Column('category',sa.String(32),nullable=False),sa.Column('times_subscribed',sa.Numeric(12,3),nullable=False),sa.Column('source',sa.String(32),nullable=False),sa.Column('observed_at',sa.DateTime(),nullable=False)); op.create_index('ix_ipo_subscriptions_ipo_symbol','ipo_subscriptions',['ipo_symbol'])
def downgrade():
 op.drop_index('ix_ipo_subscriptions_ipo_symbol',table_name='ipo_subscriptions'); op.drop_table('ipo_subscriptions'); op.drop_index('ix_ipo_applications_ipo_symbol',table_name='ipo_applications'); op.drop_table('ipo_applications')
