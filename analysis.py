"""Reproducible computational companion. See README.md for scope and provenance."""
import json
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent if '__file__' in globals() else Path.cwd()
data = json.loads((HERE / 'data.json').read_text())
origin = data.pop('_provenance')
plt.rcParams.update({'font.family':'DejaVu Sans','figure.facecolor':'#f8f5ed',
 'axes.facecolor':'#f8f5ed','axes.spines.top':False,'axes.spines.right':False,
 'font.size':10,'axes.labelcolor':'#19372c','text.color':'#19372c'})
GREEN='#28785b'; GOLD='#bd854b'; BLUE='#4e78a7'

def save(fig, header, rows):
    with (HERE / 'results.csv').open('w', newline='') as f:
        writer=csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    fig.tight_layout(rect=(0,0.06,1,1))
    fig.text(.5,.015,origin,ha='center',fontsize=8,color='#526359',wrap=True)
    fig.savefig(HERE / 'chart.png',dpi=175,bbox_inches='tight')
    plt.close(fig)

a=np.array(data['group_a'],float);b=np.array(data['group_b'],float);g=data['genes']
assert a.shape[1]==b.shape[1]==len(g)
ma=a.mean(0);mb=b.mean(0);log2=np.log2((mb+1)/(ma+1))
fig,ax=plt.subplots(figsize=(7,4))
ax.barh(g,log2,color=[GREEN if x>=0 else GOLD for x in log2]);ax.axvline(0,color='black',lw=.8)
ax.set(xlabel='log2((mean B+1)/(mean A+1))',title='Illustrative group expression differences')
save(fig,['feature','mean_A','mean_B','log2_ratio_pseudocount_1'],zip(g,ma,mb,log2))
