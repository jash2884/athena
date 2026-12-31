import csv,io
from datetime import date
REQUIRED={'symbol','date','open','high','low','close','volume'}
def parse_csv(raw: bytes):
 text=raw.decode('utf-8-sig'); reader=csv.DictReader(io.StringIO(text))
 if not reader.fieldnames or not REQUIRED.issubset({x.strip().lower() for x in reader.fieldnames}): raise ValueError('CSV needs symbol,date,open,high,low,close,volume columns')
 result=[]; errors=[]; seen=set()
 for n,row in enumerate(reader,2):
  r={k.strip().lower():v for k,v in row.items() if k}
  try:
   symbol=r['symbol'].strip().upper(); d=date.fromisoformat(r['date'].strip()); o,h,l,c=map(float,(r['open'],r['high'],r['low'],r['close'])); v=int(r['volume'])
   if not symbol or min(o,h,l,c)<0 or h<max(o,c,l) or l>min(o,c) or v<0: raise ValueError('invalid OHLCV range')
   key=(symbol,d)
   if key in seen: raise ValueError('duplicate row in file')
   seen.add(key); result.append(dict(symbol=symbol,date=d.isoformat(),open=o,high=h,low=l,close=c,volume=v,source='csv_import'))
  except Exception as e: errors.append({'row':n,'error':str(e)})
 return result,errors
