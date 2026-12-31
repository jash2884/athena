from fastapi import FastAPI,UploadFile,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.fixtures.simulated import DATA
from app.core.config import DATABASE_URL
from app.ingest import parse_csv
from app.db.session import SessionLocal
from app.db.models import Base, Instrument, HistoricalPrice, DataImport
from sqlalchemy.exc import IntegrityError
app=FastAPI(title='ATHENA Research API',version='0.2.0')
app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:3000'],allow_methods=['GET','POST','DELETE'],allow_headers=['*'])
@app.get('/api/health')
def health(): return {'status':'ok','database_configured':DATABASE_URL!='','mode':'development'}
@app.get('/api/market/overview')
def overview(): return {'simulated':True,'source':'synthetic_fixture','items':DATA}
@app.get('/api/stocks')
def stocks(q:str=''): return [x for x in DATA if q.lower() in x['symbol'].lower() or q.lower() in x['name'].lower()]
@app.get('/api/stocks/{symbol}')
def stock(symbol:str):
 x=next((x for x in DATA if x['symbol']==symbol.upper()),None)
 if not x: raise HTTPException(404,'Instrument unavailable')
 return x
@app.post('/api/import/ohlcv')
async def import_csv(file:UploadFile):
 try: rows,errors=parse_csv(await file.read())
 except (UnicodeDecodeError,ValueError) as e: raise HTTPException(422,str(e))
 db=SessionLocal()
 try:
  for row in rows:
   inst=db.get(Instrument,row['symbol'])
   if not inst: db.add(Instrument(symbol=row['symbol'],name=row['symbol']))
  db.flush(); saved=0
  for row in rows:
   if db.query(HistoricalPrice).filter_by(symbol=row['symbol'],session=row['date']).first():
    errors.append({'row':row['date'],'error':'already imported'}); continue
   db.add(HistoricalPrice(symbol=row['symbol'],session=row['date'],open=row['open'],high=row['high'],low=row['low'],close=row['close'],volume=row['volume'],source='csv_import')); saved+=1
  db.add(DataImport(filename=file.filename or 'upload.csv',status='complete',rows_imported=saved)); db.commit()
  return {'source':'csv_import','status':'persisted','accepted':saved,'errors':errors,'preview':rows[:10]}
 except Exception as e:
  db.rollback(); raise HTTPException(503,'Database unavailable; import was not stored') from e
 finally: db.close()
