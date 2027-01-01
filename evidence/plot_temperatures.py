"""Regenerate the derived chart with matplotlib (no credentials needed)."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parent
records=json.loads((p/'simulator-transcript-telemetry.json').read_text())
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(12,6.7),dpi=160)
fig.patch.set_facecolor('#F5F9FC');ax.set_facecolor('white')
fig.subplots_adjust(left=.09,right=.96,bottom=.28,top=.77)
fig.text(.09,.93,'20 readings. 6 above the 30°C threshold.',size=23,weight='bold',color='#14334D')
fig.text(.09,.875,'Faisal Textiles | Completed two-device simulation • 1 January 2027',size=12,color='#486477')
for dev,col in [('loom-01','#0874BF'),('loom-02','#17836A')]:
    rows=[s for s in records if s['deviceId']==dev]
    ax.plot([a['messageId'] for a in rows],[a['temperature'] for a in rows],'-o',lw=2.2,color=col,label=dev,markersize=6)
    for row in rows:
        if row['temperature']>30:ax.scatter(row['messageId'],row['temperature'],facecolors='none',edgecolors='#B44230',s=150,linewidths=2.1,zorder=5)
        if row['testOverheat']:ax.scatter(row['messageId'],row['temperature'],marker='D',color='#F2A541',s=50,zorder=6)
ax.axhline(30,ls='--',lw=1.8,color='#B44230',label='30°C threshold')
ax.set_xlim(.7,10.3);ax.set_ylim(18,38);ax.set_xticks(range(1,11));ax.yaxis.set_major_locator(MultipleLocator(5))
ax.grid(axis='y',color='#DDE7EF',lw=.8);ax.set_xlabel('Message sequence (per device; not a shared time axis)',labelpad=11);ax.set_ylabel('Temperature (°C)')
ax.annotate('35.5°C · controlled tests',xy=(6,35.5),xytext=(5,37),ha='center',color='#965B15',fontsize=11,arrowprops={'arrowstyle':'-','color':'#965B15'})
handles,labels=ax.get_legend_handles_labels()
handles.extend([Line2D([],[],marker='o',mfc='none',mec='#B44230',mew=2,ls='None',label='Above threshold'),Line2D([],[],marker='D',color='#F2A541',ls='None',label='Injected heat')])
fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(.53,.095),frameon=False,ncol=5,fontsize=10)
fig.text(.09,.045,'Derived from simulator console transcript; not live hardware measurements. 15 one-minute windows; 5 affected.',color='#486477',fontsize=10)
fig.savefig(p/'temperature-readings.png',dpi=160)
