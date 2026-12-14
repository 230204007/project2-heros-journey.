import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
from pathlib import Path
P=Path(__file__).resolve().parent if '__file__' in globals() else Path.cwd()
rng=np.random.default_rng(42)
n=1500
# Public attendance mix among repeat-assessed members; proxy, not new-member observations.
g=rng.choice(3,n,p=[.133,.308,.559]); visits=np.array([rng.integers(0,8) if x==0 else rng.integers(8,12) if x==1 else rng.integers(12,21) for x in g]); city=rng.choice(['Almaty','Astana'],n,p=[2/3,1/3]); gap=rng.binomial(1,np.where(visits<12,.48,.12)); contact=rng.binomial(1,.55,n); later=rng.poisson(np.maximum(1,visits*.85+contact*gap*2),n); inactive=(later<4).astype(int)
d=pd.DataFrame({'member_id':[f'S{i:04}' for i in range(n)],'join_date':pd.Timestamp('2026-01-01')+pd.to_timedelta(rng.integers(0,181,n),unit='D'),'city':city,'program':rng.choice(['STRONG','BURN','FITBODY','ATHLETE','LEGS_GLUTES'],n),'visits_days_1_28':visits,'missed_week':gap,'coach_contact':contact,'visits_days_29_56':later,'inactive_days_29_56':inactive,'target_sessions':12,'attendance_group':np.where(visits<12,'Below target','Met target')})
raw=pd.concat([d,d.iloc[:20]],ignore_index=True); raw.loc[0:14,'city']=raw.loc[0:14,'city'].str.lower().map(lambda s:' '+s+' '); raw.loc[15:24,'program']=None; raw.to_csv(P/'data_raw.csv',index=False)
# Clean raw file; duplicates introduced before formatting are resolved by member ID after normalization.
a=pd.read_csv(P/'data_raw.csv'); a['city']=a.city.str.strip().str.title(); a['program']=a.program.fillna('Unknown'); a['join_date']=pd.to_datetime(a.join_date); a=a.drop_duplicates('member_id',keep='last'); assert len(a)==n and not a.isna().any().any(); assert a.visits_days_1_28.between(0,28).all(); assert (a.visits_days_29_56>=0).all(); a.to_csv(P/'data_clean.csv',index=False)
# Prespecified tests: H1a below-target members have fewer subsequent visits; H1b inactivity differs by missed-week status. Two-sided tests.
x=a.loc[a.attendance_group=='Below target','visits_days_29_56']; y=a.loc[a.attendance_group=='Met target','visits_days_29_56']; t=stats.ttest_ind(x,y,equal_var=False); tab=pd.crosstab(a.missed_week,a.inactive_days_29_56); chi=stats.chi2_contingency(tab,correction=False); rates=a.groupby('missed_week').inactive_days_29_56.mean(); print(len(a),len(x),len(y),x.mean(),y.mean(),t,tab,chi,rates)
fig,ax=plt.subplots(); a.groupby('attendance_group').visits_days_29_56.mean().plot.bar(ax=ax,rot=0); ax.set_ylabel('Mean sessions, days 29–56'); ax.set_title('Simulated follow-up attendance'); fig.tight_layout(); fig.savefig(P/'attendance.png',dpi=150); plt.close(fig)
fig,ax=plt.subplots(); (rates*100).rename(index={0:'No missed week',1:'Missed week'}).plot.bar(ax=ax,rot=0); ax.set_ylabel('Inactive (%)'); ax.set_title('Simulated inactivity by early missed week'); fig.tight_layout(); fig.savefig(P/'inactivity.png',dpi=150); plt.close(fig)
