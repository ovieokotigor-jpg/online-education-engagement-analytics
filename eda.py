"""Run after pipeline.py. Generates seven charts, dashboard and calculated README."""
from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
NAVY='#253052';PURPLE='#8061c3';GOLD='#d7a33b';PALE='#eeebf7'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','axes.titlecolor':NAVY,'figure.facecolor':'white','savefig.facecolor':'white'})
def main():
 with sqlite3.connect(ROOT/'education.sqlite') as c:d=pd.read_sql('SELECT * FROM enrollment_mart',c)
 m=pd.read_csv(ROOT/'reports/monthly.csv');courses=pd.read_csv(ROOT/'reports/courses.csv');ch=pd.read_csv(ROOT/'reports/channels.csv');ret=pd.read_csv(ROOT/'reports/retention.csv')
 mature=d[d.mature_8w==1];figs=[]
 def save(fig,name,note):
  fig.text(.07,.015,note,fontsize=8,color='#626b7d');fig.tight_layout(rect=[0,.05,1,1]);fig.savefig(ROOT/'charts'/f'{name}.png',dpi=160);plt.close(fig)
 f,axs=plt.subplots(2,1,figsize=(12,7),sharex=True)
 axs[0].bar(m.month,m.enrollments,color=NAVY);axs[0].set_ylabel('Enrolments');axs[0].set_title('Purchasing peaks do not guarantee learning outcomes',loc='left')
 axs[1].plot(m.month,m.completion*100,color=PURPLE,marker='o');axs[1].set_ylabel('8-week completion (%)');axs[1].set_ylim(0,100);axs[1].tick_params(axis='x',rotation=60)
 save(f,'01_demand_and_completion','Enrolment cohorts; completion excludes records without eight observed weeks. December 2025 has no mature records.')
 f,a=plt.subplots(figsize=(11,6));p=courses.sort_values('completion');y=np.arange(len(p));a.hlines(y,p.completion*100,p.activation*100,color='#b9bfd0');a.scatter(p.completion*100,y,label='8-week completion',color=PURPLE);a.scatter(p.activation*100,y,label='Week-1 activation',color=GOLD);a.set_yticks(y,p.course_name);a.set_xlim(0,100);a.set_xlabel('Eligible enrolments (%)');a.set_title('The gap between getting started and finishing',loc='left');a.legend()
 save(f,'02_course_dumbbell','Activation and completion have different observation windows and denominators; raw course mixes differ.')
 f,a=plt.subplots(figsize=(12,6));p=ret.pivot(index='cohort',columns='week_number',values='active_share');im=a.imshow(p,aspect='auto',vmin=0,vmax=1,cmap='Purples');a.set_xticks(range(8),range(1,9));a.set_yticks(range(len(p)),p.index);a.set_xlabel('Week since enrolment');a.set_title('Where learner activity fades',loc='left');f.colorbar(im,ax=a,label='Active share');save(f,'03_cohort_heatmap','Denominator: enrolments with a complete observed week. Blank cells are unobserved, not zero activity. Counts: reports/retention.csv.')
 f,a=plt.subplots(figsize=(10,6));gross=d.paid_ngn.sum()/1e6;refund=d.refund_ngn.sum()/1e6;net=gross-refund
 a.bar(['Paid','Refunded','Net collections'],[gross,refund,net],bottom=[0,net,0],color=[NAVY,GOLD,PURPLE]);a.set_ylabel('NGN million');a.set_title('Reconcile learner payments to net collections',loc='left')
 for i,v in enumerate([gross,-refund,net]):a.text(i,[gross,gross,net][i]+1,f'{v:,.2f}',ha='center')
 save(f,'04_collections_bridge','Refunds observed by 31 Dec 2025. Net collections are not recognized revenue, profit or payment-processor settlement.')
 f,a=plt.subplots(figsize=(10,6))
 for device,g in mature.groupby('device'):
  x=np.sort(g.lessons_completed/g.total_lessons*100);a.step(x,np.arange(1,len(x)+1)/len(x)*100,where='post',label=f'{device} (n={len(g):,})')
 a.set_xlabel('Lessons completed (%)');a.set_ylabel('Cumulative share of mature enrolments (%)');a.set_title('Progress distribution shows more than an average',loc='left');a.legend();save(f,'05_progress_ecdf','All mature enrolments, including refunds and zero activity. Device differences are associations, not causal effects.')
 f,a=plt.subplots(figsize=(10,6));a.scatter(ch.refund_value_rate*100,ch.completion*100,s=ch.enrollments/4,color=PURPLE,alpha=.7)
 for _,r in ch.iterrows():a.annotate(r.channel,(r.refund_value_rate*100,r.completion*100),xytext=({'organic':(-25,-20),'partner':(-25,18),'referral':(12,8),'paid social':(12,6)}[r.channel]),textcoords='offset points',arrowprops={'arrowstyle':'-','color':'#999999'},fontsize=9)
 a.set_xlabel('Refunded value / paid value (%)');a.set_ylabel('8-week completion (%)');a.set_ylim(0,100);a.margins(x=.3);a.set_title('Acquisition quality includes learning and refunds',loc='left');save(f,'06_channel_bubbles','Bubble area represents enrolment count. Refund window is incomplete for recent purchases; no acquisition costs or ROI modeled.')
 f,a=plt.subplots(figsize=(10,6));g=mature.groupby('activated_week1').completed_8w.agg(['mean','count']);a.bar(['No week-1 activity','Week-1 active'],g['mean']*100,color=[GOLD,PURPLE]);a.set_ylim(0,100);a.set_ylabel('8-week completion (%)');a.set_title('Early engagement is a useful descriptive signal',loc='left')
 for i,(_,r) in enumerate(g.iterrows()):a.text(i,r['mean']*100+2,f"{r['mean']:.1%} • n={int(r['count']):,}",ha='center')
 save(f,'07_activation_and_completion','Not an intervention effect: motivation and dropout are shared simulation drivers. No predictive model is trained.')
 # Single-page, static executive dashboard.
 f=plt.figure(figsize=(16,9),facecolor='#f3f4fa');gs=f.add_gridspec(3,3,height_ratios=[.65,2,2],left=.13,right=.97,top=.86,bottom=.12,hspace=.5,wspace=.3)
 f.text(.07,.94,'LEARNING / INSIGHTS',fontsize=23,weight='bold',color=NAVY);f.text(.07,.90,'Online education • 2024–2025 • Synthetic data • As of 31 December 2025',fontsize=11,color='#626b7d')
 metrics=[('NET COLLECTIONS',f'NGN {net:.1f}m'),('8-WEEK COMPLETION',f'{mature.completed_8w.mean():.1%}'),('VALID ENROLMENTS',f'{len(d):,}')]
 for i,(label,value) in enumerate(metrics):
  a=f.add_subplot(gs[0,i]);a.set_facecolor('white');a.text(.04,.7,label,transform=a.transAxes,color='#626b7d',fontsize=10);a.text(.04,.12,value,transform=a.transAxes,color=NAVY,fontsize=24,weight='bold');a.set_xticks([]);a.set_yticks([])
 a=f.add_subplot(gs[1,:2]);a.bar(range(len(m)),m.enrollments,color=PURPLE);a.set_xticks([0,6,12,18,23],m.month.iloc[[0,6,12,18,23]]);a.set_title('Enrolment demand',loc='left');a.set_ylabel('Enrolments')
 a=f.add_subplot(gs[1,2]);rate=mature.completed_8w.mean();a.pie([rate,1-rate],colors=[PURPLE,PALE],startangle=90,wedgeprops={'width':.25,'edgecolor':'white'});a.text(0,0,f'{rate:.1%}',ha='center',va='center',fontsize=22,color=NAVY,weight='bold');a.set_title('Completed within 8 weeks');a.text(0,-1.25,f'{len(mature):,} mature enrolments',ha='center',fontsize=9)
 a=f.add_subplot(gs[2,0]);top=courses.nlargest(6,'enrollments').sort_values('completion');a.barh(top.course_name,top.completion*100,color=PURPLE);a.set_xlim(0,100);a.set_xlabel('8-week completion (%)');a.set_title('Six largest courses',loc='left')
 a=f.add_subplot(gs[2,1:]);a.axis('off');a.set_title('Acquisition scorecard',loc='left',pad=15)
 rows=[[r.channel,f'{r.enrollments:,}',f'{r.completion:.1%}',f'{r.refund_value_rate:.1%}',f'{r.net_ngn/1e6:.1f}'] for _,r in ch.iterrows()]
 t=a.table(cellText=rows,colLabels=['Channel','Enrolments','Completion','Refund value','Net NGN m'],cellLoc='left',colLoc='left',bbox=[0,.15,1,.8]);t.auto_set_font_size(False);t.set_fontsize(10)
 for (ri,ci),cell in t.get_celld().items():cell.set_edgecolor('white');cell.set_facecolor(NAVY if ri==0 else PALE if ri%2==0 else 'white');cell.set_text_props(color='white' if ri==0 else NAVY)
 f.text(.07,.025,'Completion: full 8-week cohorts only  |  Refund value: observed refunds / payments  |  Static report; no live filters',fontsize=9,color='#626b7d')
 f.savefig(ROOT/'dashboard/dashboard.png',dpi=180,facecolor=f.get_facecolor());f.savefig(ROOT/'dashboard/dashboard.pdf',facecolor=f.get_facecolor());plt.close(f)
 findings=f'''- **{len(d):,}** valid enrolments; **{len(mature):,}** have a full eight-week observation window.
- **{mature.completed_8w.mean():.1%}** completed all lessons within eight weeks.
- **NGN {net:,.2f} million** in net collections, after **NGN {refund:,.2f} million** in observed refunds.
- **{d.activated_week1.mean():.1%}** activated in their first week among eligible enrolments.
- Highest observed course completion: **{courses.loc[courses.completion.idxmax(),'course_name']}**, **{courses.completion.max():.1%}**. This is unadjusted for learner mix.
'''
 (ROOT/'analysis/findings.md').write_text('# Calculated findings\n\n'+findings)
 template=(ROOT/'README_TEMPLATE.md').read_text();(ROOT/'README.md').write_text(template.replace('{{FINDINGS}}',findings))
 print(findings)
if __name__=='__main__':main()
