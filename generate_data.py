"""Reproducible fictional education platform. No real personal information."""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
ASOF=pd.Timestamp('2025-12-31')
def generate():
 rng=np.random.default_rng(20261126);out=ROOT/'data/raw';out.mkdir(parents=True,exist_ok=True)
 learners=pd.DataFrame({'learner_id':range(1,5001),'age_band':rng.choice(['18–24','25–34','35–44','45+'],5000,p=[.35,.40,.18,.07]),'region':rng.choice(['South West','South South','North Central','Other'],5000,p=[.4,.25,.2,.15]),'employment':rng.choice(['Student','Employed','Seeking work'],5000,p=[.35,.45,.2]),'device':rng.choice(['Mobile','Desktop','Tablet'],5000,p=[.62,.33,.05])})
 courses=pd.DataFrame([(i+1,n,cat,lessons,price,difficulty) for i,(n,cat,lessons,price,difficulty) in enumerate([
 ('Excel Foundations','Data',20,18000,1),('SQL Analytics','Data',28,35000,2),('Python Analysis','Data',32,45000,3),('Power BI','Data',24,38000,2),('Project Planning','Business',20,25000,1),('Business Writing','Business',16,15000,1),('Digital Marketing','Business',24,30000,2),('Product Design','Design',28,42000,2),('CAD Essentials','Engineering',28,40000,2),('Maintenance Basics','Engineering',24,32000,2),('Web Development','Technology',36,50000,3),('Cybersecurity Intro','Technology',28,45000,3)])],columns=['course_id','course_name','category','total_lessons','list_price_ngn','difficulty'])
 dates=pd.date_range('2024-01-01','2025-12-31');weights=np.array([(1+.0008*i)*(1.7 if d.month in [1,9] else 1)*(1.3 if d.weekday()>=5 else 1) for i,d in enumerate(dates)]);weights/=weights.sum()
 enroll=[];activity=[];refunds=[]
 for eid,day in enumerate(sorted(rng.choice(len(dates),8000,p=weights)),1):
  date=dates[day];lid=int(rng.integers(1,5001));c=courses.iloc[rng.choice(12,p=np.array([18,12,10,12,8,5,9,5,7,5,5,4])/100)];l=learners.iloc[lid-1]
  channel=rng.choice(['Organic','Paid social','Referral','Partner'],p=[.35,.35,.2,.1]);discount=float(rng.choice([0,.15,.3],p=[.5,.3,.2]));paid=round(c.list_price_ngn*(1-discount)*(1.08 if date.year==2025 else 1),2)
  refund=rng.random()<(.065+(.035 if channel=='Paid social' else 0)+(.03 if discount==.3 else 0))
  enroll.append([eid,lid,int(c.course_id),str(date.date()),channel,discount,paid])
  refunddate=date+pd.Timedelta(days=int(rng.integers(1,15))) if refund else None
  if refund and refunddate<=ASOF:refunds.append([len(refunds)+1,eid,str(refunddate.date()),paid,rng.choice(['Schedule conflict','Wrong course','Technical access'],p=[.5,.35,.15])])
  motivation=rng.beta(3,2);active=not refund and rng.random()<.9;completed=0
  for week in range(1,9):
   end=date+pd.Timedelta(days=7*week-1)
   if end>ASOF:break
   if active and rng.random()<(.075+ .025*c.difficulty+(.035 if l.device=='Mobile' else 0)):active=False
   sessions=int(rng.poisson(1.2+4*motivation)) if active else 0
   new=min(int(c.total_lessons)-completed,int(rng.poisson(sessions*.9))) if sessions else 0
   completed+=new;minutes=round(float(rng.lognormal(3.1,.45)*sessions),1) if sessions else 0.
   activity.append([len(activity)+1,eid,week,str(end.date()),sessions,minutes,new])
 raw=pd.DataFrame(enroll,columns=['enrollment_id','learner_id','course_id','enrolled_at','channel','discount_rate','paid_ngn'])
 # Non-overlapping errors; raw is preserved, IDs unique only after deduplication.
 idx=rng.permutation(8000);raw.loc[idx[:20],'course_id']=999;raw.loc[idx[20:40],'paid_ngn']=-50
 raw.loc[idx[40:140],'channel']=raw.loc[idx[40:140],'channel'].str.upper().map(lambda s:' '+s+' ')
 raw.loc[idx[140:240],'enrolled_at']=pd.to_datetime(raw.loc[idx[140:240],'enrolled_at']).dt.strftime('%d/%m/%Y')
 raw=pd.concat([raw,raw.iloc[idx[300:380]]],ignore_index=True)
 learners.loc[rng.choice(5000,100,replace=False),'employment']=None
 for name,df in [('learners',learners),('courses',courses),('enrollments',raw),('weekly_activity',pd.DataFrame(activity,columns=['activity_id','enrollment_id','week_number','week_end','sessions','minutes','lessons_completed'])),('refunds',pd.DataFrame(refunds,columns=['refund_id','enrollment_id','refund_date','refund_ngn','reason']))]:df.to_csv(out/f'{name}.csv',index=False)
if __name__=='__main__':generate()
