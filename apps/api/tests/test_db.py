from datetime import date
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.db.models import Base, Instrument, HistoricalPrice, WatchlistItem

@pytest.fixture
def db():
    engine=create_engine('sqlite:///:memory:')
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session

def test_schema_persists_watchlist_and_prices(db):
    db.add(Instrument(symbol='TST',name='Test Co'))
    db.flush()
    db.add(WatchlistItem(symbol='TST'))
    db.add(HistoricalPrice(symbol='TST',session=date(2024,1,2),open=1,high=2,low=1,close=2,volume=10,source='csv_import'))
    db.commit()
    assert db.get(WatchlistItem,'TST') is not None
    assert db.query(HistoricalPrice).count()==1

def test_duplicate_symbol_session_rejected(db):
    db.add(Instrument(symbol='TST',name='Test Co')); db.flush()
    attrs=dict(symbol='TST',session=date(2024,1,2),open=1,high=2,low=1,close=2,volume=10,source='csv_import')
    db.add_all([HistoricalPrice(**attrs),HistoricalPrice(**attrs)])
    with pytest.raises(IntegrityError): db.commit()
