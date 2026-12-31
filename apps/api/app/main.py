from fastapi import FastAPI,UploadFile,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.fixtures.simulated import DATA
from app.core.config import DATABASE_URL
from app.ingest import parse_csv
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
 return {'source':'csv_import','status':'validated_not_persisted','accepted':len(rows),'errors':errors,'preview':rows[:10]}
