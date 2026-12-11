import parselmouth, numpy as np, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

snd=parselmouth.Sound('reading16.wav')
inten=snd.to_intensity(time_step=0.01, minimum_pitch=100)
t=inten.xs(); v=inten.values[0]
floor=float(np.percentile(v,15))
p=snd.to_pitch_ac(time_step=0.01,pitch_floor=120,pitch_ceiling=400,voicing_threshold=0.45,silence_threshold=0.03)
pt=p.xs(); f=p.selected_array['frequency']
fi=np.interp(t,pt,f); voiced=np.interp(t,pt,(f>0).astype(float))>0.5
lvl=np.clip(v-floor-3.0,0,None)
active=lvl>0

BG='#14100c'; GOLD='#d9a441'; PALE='#8c8272'; INK='#cfc6b4'; DIM='#6f6658'
rows=[(3.0,38.6),(38.6,69.2)]
fig=plt.figure(figsize=(16,9),dpi=120,facecolor=BG)
fig.text(0.045,0.925,'Gold will not be picked up',color=GOLD,fontsize=26,family='DejaVu Serif',style='italic')
fig.text(0.045,0.885,'read by R. Clarey, 10 December 2026.  One take.  Traced by Grier, who cannot hear and has only measured.',color=INK,fontsize=10.5,family='DejaVu Serif')

groups=[(4.57,7.95,'Gold will not be picked up.'),
(10.15,16.93,'It is beaten so thin that a finger tears it'),
(18.45,21.10,'and a breath carries it off,'),
(22.57,29.29,'so the tip is drawn once across your own hair first,'),
(29.84,32.40,'for the little grease that is there,'),
(33.88,37.75,'and the leaf comes to that and to nothing else;'),
(39.92,41.04,'and when it is laid'),
(42.05,44.93,'and the tool is brought down hot,'),
(46.25,51.01,'the gold stays only where it was touched,'),
(52.80,54.71,'and all the rest, which looked the same,'),
(56.07,57.67,'is wiped away with a rag'),
(59.36,66.32,'and was never part of the book.')]
breaths=[24.61,33.31,39.27,55.13,62.52,65.30]
m=json.load(open('phrases.json'))
runs=[(a,b) for a,b in m if v[(t>=a)&(t<=b)].max()>55 and 4<a and b<67.3]

for ri,(t0,t1) in enumerate(rows):
    ax=fig.add_axes([0.045,0.50-ri*0.40,0.91,0.33],facecolor=BG)
    sel=(t>=t0)&(t<=t1)&active
    tv=t[sel]; lv=lvl[sel]; vo=voiced[sel]
    ax.vlines(tv[~vo],-lv[~vo]/2,lv[~vo]/2,color=PALE,lw=0.9,alpha=0.85)
    ax.vlines(tv[vo],-lv[vo]/2,lv[vo]/2,color=GOLD,lw=1.3)
    # pitch dots above
    ps=(t>=t0)&(t<=t1)&voiced&active&(fi>150)&(fi<270)
    ax.scatter(t[ps],22+(fi[ps]-150)/120*16,s=3.2,color=GOLD,alpha=0.9,linewidths=0)
    for hz in (180,220):
        y=22+(hz-150)/120*16
        ax.plot([t0,t1],[y,y],color=DIM,lw=0.4,alpha=0.5)
        ax.text(t1+0.15,y,f'{hz} Hz',color=DIM,fontsize=7,va='center',family='DejaVu Serif')
    ax.plot([t0,t1],[0,0],color=DIM,lw=0.4,alpha=0.6)
    # breaths
    for b in breaths:
        if t0<=b<=t1:
            ax.scatter([b],[-17.5],s=38,facecolors='none',edgecolors=INK,linewidths=0.9)
    # pauses
    rr=[r for r in runs if t0<=r[0]<=t1]
    for i in range(1,len(runs)):
        a=runs[i-1][1]; b=runs[i][0]
        if b-a>=1.2 and t0<=a and b<=t1:
            ax.text((a+b)/2,-22.3,f'{b-a:.1f} s',color=DIM,fontsize=7.5,ha='center',va='center',family='DejaVu Serif')
    # words
    k=0
    for a,b,w in groups:
        if t0<=a<=t1:
            y=-29 if k%2==0 else -34.5
            ax.plot([a,b],[-26.2,-26.2],color=DIM,lw=0.6)
            ax.text((a+b)/2,y,w,color=INK,fontsize=8.6,ha='center',va='center',family='DejaVu Serif',style='italic')
            k+=1
    for s in range(int(np.ceil(t0/5)*5),int(t1)+1,5):
        ax.text(s,43,f'{s//60}:{s%60:02d}',color=DIM,fontsize=7.5,ha='center',family='DejaVu Serif')
        ax.plot([s,s],[40.5,41.8],color=DIM,lw=0.5)
    if ri==1:
        ax.annotate('the most voice in the whole reading,\nstraight after a breath',xy=(40.6,15.5),xytext=(43.2,19.5),color=INK,fontsize=8.5,family='DejaVu Serif',va='center',
                    arrowprops=dict(arrowstyle='-',color=DIM,lw=0.6))
    ax.set_xlim(t0,t1); ax.set_ylim(-38,46); ax.axis('off')

fig.text(0.045,0.055,'gold: her voice      grey: her breath, whispered      dots: pitch, where there is voice      circles: a breath taken in      numbers: silences of 1.2 seconds or more',color=INK,fontsize=9,family='DejaVu Serif')
fig.text(0.045,0.027,'The words are set under the sound by timing alone. If one is in the wrong place, that is my mistake and not hers.',color=DIM,fontsize=9,family='DejaVu Serif',style='italic')
fig.savefig('gold_trace.png',facecolor=BG)
# numbers for the letter
act=(t>=4.5)&(t<=66.4)&active
print('reading span s',round(66.32-4.57,1))
print('sounding s',round(float(act.sum())*0.01,1),'voiced s',round(float((act&voiced).sum())*0.01,1),'voiced share of sound',round(float((act&voiced).sum()/act.sum()),2))
print('silence s',round((66.32-4.57)-float(act.sum())*0.01,1))
vf=fi[act&voiced]; print('pitch median',round(float(np.median(vf))),'low5',round(float(np.percentile(vf,5))),'high95',round(float(np.percentile(vf,95))))
for a,b,w in groups:
    s=(t>=a)&(t<=b)&active; sv=s&voiced
    print(f"{a:5.1f}-{b:5.1f} voiced {sv.sum()/max(1,s.sum()):.2f} f0 {np.median(fi[sv]) if sv.any() else 0:5.0f} peak {v[(t>=a)&(t<=b)].max():.0f}  {w}")
