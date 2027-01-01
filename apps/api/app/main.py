from fastapi import FastAPI,UploadFile,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.fixtures.simulated import DATA
from app.core.config import DATABASE_URL
from app.ingest import parse_csv
from app.db.session import SessionLocal
from app.db.models import Base, Instrument, HistoricalPrice, DataImport, IPO, IPOApplication
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
app=FastAPI(title='ATHENA Research API',version='0.2.0')
app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:3000'],allow_methods=['GET','POST','DELETE'],allow_headers=['*'])
@app.get('/api/health')
def health(): return {'status':'ok','database_configured':DATABASE_URL!='','mode':'development'}
@app.get('/api/ready')
def readiness():
 db=SessionLocal()
 try:
  db.execute(text('SELECT 1')); return {'status':'ready','database':'connected'}
 except Exception:
  raise HTTPException(503,{'status':'not_ready','database':'unavailable'})
 finally: db.close()
@app.get('/api/market/overview')
def overview(): return {'simulated':True,'source':'synthetic_fixture','items':DATA}
@app.get('/api/stocks')
def stocks(q:str=''):
 fixtures=[x for x in DATA if q.lower() in x['symbol'].lower() or q.lower() in x['name'].lower()]
 db=SessionLocal()
 try:
  stored=db.query(Instrument).filter(Instrument.symbol.ilike(f'%{q}%')|Instrument.name.ilike(f'%{q}%')).all()
  merged={x['symbol']:x for x in fixtures}
  for x in stored: merged.setdefault(x.symbol,{'symbol':x.symbol,'name':x.name,'source':'csv_import','simulated':False,'price':None,'change_pct':None,'volume':None})
  return list(merged.values())
 except Exception: return fixtures
 finally: db.close()
@app.get('/api/stocks/{symbol}')
def stock(symbol:str):
 x=next((x for x in DATA if x['symbol']==symbol.upper()),None)
 if x: return x
 db=SessionLocal()
 try:
  stored=db.get(Instrument,symbol.upper())
  if not stored: raise HTTPException(404,'Instrument unavailable')
  last=db.query(HistoricalPrice).filter_by(symbol=symbol.upper()).order_by(HistoricalPrice.session.desc()).first()
  return {'symbol':stored.symbol,'name':stored.name,'source':'csv_import' if last else 'unavailable','simulated':False,'price':float(last.close) if last else None,'change_pct':None,'volume':last.volume if last else None}
 except HTTPException: raise
 except Exception as e: raise HTTPException(503,'Database unavailable') from e
 finally: db.close()
@app.post('/api/import/ohlcv')
async def import_csv(file:UploadFile):
 raw=await file.read()
 if len(raw)>10*1024*1024: raise HTTPException(413,'CSV exceeds 10 MB limit')
 try: rows,errors=parse_csv(raw)
 except (UnicodeDecodeError,ValueError) as e: raise HTTPException(422,str(e))
 db=SessionLocal()
 try:
  for row in rows:
   inst=db.get(Instrument,row['symbol'])
   if not inst: db.add(Instrument(symbol=row['symbol'],name=row['symbol']))
  if not rows: raise HTTPException(422,'CSV contains no valid rows')
  db.flush(); saved=0
  for row in rows:
   if db.query(HistoricalPrice).filter_by(symbol=row['symbol'],session=__import__('datetime').date.fromisoformat(row['date'])).first():
    errors.append({'row':row['date'],'error':'already imported'}); continue
   db.add(HistoricalPrice(symbol=row['symbol'],session=__import__('datetime').date.fromisoformat(row['date']),open=row['open'],high=row['high'],low=row['low'],close=row['close'],volume=row['volume'],source='csv_import')); saved+=1
  db.add(DataImport(filename=file.filename or 'upload.csv',status='complete',rows_imported=saved)); db.commit()
  return {'source':'csv_import','status':'persisted','accepted':saved,'errors':errors,'preview':rows[:10]}
 except Exception as e:
  db.rollback(); raise HTTPException(503,'Database unavailable; import was not stored') from e
 finally: db.close()
@app.get('/api/watchlist')
def watchlist():
 db=SessionLocal()
 try: return [{'symbol':x.symbol,'name':x.name} for x in db.query(Instrument).join(__import__('app.db.models',fromlist=['WatchlistItem']).WatchlistItem).all()]
 except Exception as e: raise HTTPException(503,'Database unavailable') from e
 finally: db.close()
@app.post('/api/watchlist/{symbol}')
def add_watchlist(symbol:str):
 from app.db.models import WatchlistItem
 symbol=symbol.upper(); db=SessionLocal()
 try:
  instrument=db.get(Instrument,symbol)
  if not instrument:
   fixture=next((x for x in DATA if x['symbol']==symbol),None)
   if not fixture: raise HTTPException(404,'Instrument unavailable')
   instrument=Instrument(symbol=symbol,name=fixture['name']); db.add(instrument); db.flush()
  if not db.get(WatchlistItem,symbol): db.add(WatchlistItem(symbol=symbol))
  db.commit(); return {'symbol':symbol,'status':'saved'}
 except HTTPException: raise
 except Exception as e: db.rollback(); raise HTTPException(503,'Database unavailable') from e
 finally: db.close()
@app.delete('/api/watchlist/{symbol}')
def remove_watchlist(symbol:str):
 from app.db.models import WatchlistItem
 db=SessionLocal()
 try:
  item=db.get(WatchlistItem,symbol.upper())
  if item: db.delete(item); db.commit()
  return {'symbol':symbol.upper(),'status':'removed'}
 except Exception as e: db.rollback(); raise HTTPException(503,'Database unavailable') from e
 finally: db.close()
@app.get('/api/stocks/{symbol}/history')
def history(symbol:str):
 db=SessionLocal()
 try:
  rows=db.query(HistoricalPrice).filter_by(symbol=symbol.upper()).order_by(HistoricalPrice.session).all()
  return {'source':'csv_import' if rows else 'unavailable','items':[{'time':r.session.isoformat(),'open':float(r.open),'high':float(r.high),'low':float(r.low),'close':float(r.close),'volume':r.volume} for r in rows]}
 except Exception as e: raise HTTPException(503,'Database unavailable') from e
 finally: db.close()

@app.get('/api/ipos')
def ipos(status:str|None=None,segment:str|None=None):
 db=SessionLocal()
 try:
  query=db.query(IPO)
  if status: query=query.filter(IPO.status==status.lower())
  if segment: query=query.filter(IPO.segment==segment.upper())
  return [{'symbol':i.symbol,'name':i.name,'status':i.status,'segment':i.segment,'source':i.source} for i in query.order_by(IPO.name).all()]
 except Exception as e: raise HTTPException(503,'Database unavailable') from e
 finally: db.close()
@app.get('/api/ipos/{symbol}')
def ipo_detail(symbol:str):
 db=SessionLocal()
 try:
  item=db.get(IPO,symbol.upper())
  if not item: raise HTTPException(404,'IPO unavailable; no verified record exists')
  return {'symbol':item.symbol,'name':item.name,'status':item.status,'segment':item.segment,'source':item.source}
 finally: db.close()
@app.post('/api/ipos/{symbol}/applications')
def track_ipo_application(symbol:str,category:str,lots:int):
 if lots<1 or lots>100000: raise HTTPException(422,'lots must be between 1 and 100000')
 db=SessionLocal()
 try:
  if not db.get(IPO,symbol.upper()): raise HTTPException(404,'IPO unavailable; application not stored')
  item=IPOApplication(ipo_symbol=symbol.upper(),category=category,status='planned',lots=lots)
  db.add(item); db.commit(); return {'id':item.id,'status':item.status}
 except HTTPException: raise
 except Exception as e: db.rollback(); raise HTTPException(503,'Database unavailable') from e
 finally: db.close()
@app.post('/api/import/ohlcv/validate')
async def validate_csv(file:UploadFile):
 raw=await file.read()
 if len(raw)>10*1024*1024: raise HTTPException(413,'CSV exceeds 10 MB limit')
 try: rows,errors=parse_csv(raw)
 except (UnicodeDecodeError,ValueError) as e: raise HTTPException(422,str(e))
 return {'source':'csv_upload','status':'validated','accepted':len(rows),'errors':errors,'preview':rows[:25]}
