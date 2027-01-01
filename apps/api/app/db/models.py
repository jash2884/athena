from datetime import date, datetime
from sqlalchemy import Date, DateTime, ForeignKey, Index, Numeric, String, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
class Base(DeclarativeBase): pass
class Instrument(Base):
 __tablename__='instruments'
 symbol: Mapped[str]=mapped_column(String(32),primary_key=True); name: Mapped[str]=mapped_column(String(160),nullable=False,index=True); exchange: Mapped[str]=mapped_column(String(8),default='NSE')
class HistoricalPrice(Base):
 __tablename__='historical_prices'; __table_args__=(UniqueConstraint('symbol','session',name='uq_price_symbol_session'),Index('ix_price_session','session'))
 id: Mapped[int]=mapped_column(primary_key=True); symbol: Mapped[str]=mapped_column(ForeignKey('instruments.symbol',ondelete='CASCADE')); session: Mapped[date]=mapped_column(Date); open: Mapped[float]=mapped_column(Numeric(14,4)); high: Mapped[float]=mapped_column(Numeric(14,4)); low: Mapped[float]=mapped_column(Numeric(14,4)); close: Mapped[float]=mapped_column(Numeric(14,4)); volume: Mapped[int]=mapped_column(); source: Mapped[str]=mapped_column(String(32)); imported_at: Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class WatchlistItem(Base):
 __tablename__='watchlist_items'; symbol: Mapped[str]=mapped_column(ForeignKey('instruments.symbol',ondelete='CASCADE'),primary_key=True); created_at: Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class IPO(Base):
 __tablename__='ipos'; symbol: Mapped[str]=mapped_column(String(32),primary_key=True); name: Mapped[str]=mapped_column(String(160)); status: Mapped[str]=mapped_column(String(16),index=True); segment: Mapped[str]=mapped_column(String(16)); source: Mapped[str]=mapped_column(String(32),default='unavailable')
class DataImport(Base):
 __tablename__='data_imports'; id: Mapped[int]=mapped_column(primary_key=True); filename: Mapped[str]=mapped_column(String(255)); status: Mapped[str]=mapped_column(String(16)); rows_imported: Mapped[int]=mapped_column(default=0); created_at: Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class IPOApplication(Base):
 __tablename__='ipo_applications'; id: Mapped[int]=mapped_column(primary_key=True); ipo_symbol: Mapped[str]=mapped_column(ForeignKey('ipos.symbol',ondelete='CASCADE'),index=True); category: Mapped[str]=mapped_column(String(32)); lots: Mapped[int]=mapped_column(); status: Mapped[str]=mapped_column(String(24),default='planned'); notes: Mapped[str]=mapped_column(String(500),default=''); created_at: Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class Subscription(Base):
 __tablename__='ipo_subscriptions'; id: Mapped[int]=mapped_column(primary_key=True); ipo_symbol: Mapped[str]=mapped_column(ForeignKey('ipos.symbol',ondelete='CASCADE'),index=True); category: Mapped[str]=mapped_column(String(32)); times_subscribed: Mapped[float]=mapped_column(Numeric(12,3)); source: Mapped[str]=mapped_column(String(32)); observed_at: Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
