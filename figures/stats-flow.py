import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

W, H = 100.0, 182.0
fig = plt.figure(figsize=(8.27, 11.69*182/141.4))
ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H)
ax.invert_yaxis(); ax.axis("off")

INK="#1b1b1b"; MUTE="#5e5e5e"; LINE="#8a8a8a"
BLUE="#E6F1FB"; BLUEE="#185FA5"; BLUET="#0C447C"
TEAL="#E1F5EE"; TEALE="#0F6E56"; TEALT="#085041"
PURP="#EEEDFE"; PURPE="#534AB7"; PURPT="#3C3489"
GREY="#F1F1F1"; GREYE="#9a9a9a"
RED="#FCEBEB";  REDE="#A32D2D";  REDT="#791F1F"
AMB="#FAEEDA";  AMBE="#854F0B";  AMBT="#633806"
GRN="#EAF3DE";  GRNE="#3B6D11";  GRNT="#27500A"

def box(x,y,w,h,title,sub=None,fc=GREY,ec=GREYE,tc=INK,sc=MUTE,ts=6.2,ss=5.2,lw=0.7):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=0.9",fc=fc,ec=ec,lw=lw,zorder=2))
    if sub:
        ax.text(x+w/2,y+h/2-h*0.19,title,ha="center",va="center",fontsize=ts,color=tc,weight="bold",zorder=3)
        ax.text(x+w/2,y+h/2+h*0.22,sub,ha="center",va="center",fontsize=ss,color=sc,zorder=3)
    else:
        ax.text(x+w/2,y+h/2,title,ha="center",va="center",fontsize=ts,color=tc,weight="bold",zorder=3)

def arrow(x1,y1,x2,y2,c=LINE,lw=0.8):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=7,lw=lw,color=c,shrinkA=0,shrinkB=0,zorder=1))

def lane(y,h,label):
    ax.add_patch(Rectangle((2.5,y),W-5,h,fc="#FBFBFB",ec="#E2E2E2",lw=0.6,zorder=0))
    ax.text(4.2,y+1.9,label,ha="left",va="center",fontsize=5.6,color=MUTE,weight="bold",zorder=1)
def note(y,s,c=MUTE,fs=5.2,x=5):
    ax.text(x,y,s,fontsize=fs,color=c,va="center")

ax.text(4,5.0,"Statistical analysis",fontsize=9.6,color=INK,weight="bold",va="center")
ax.text(4,8.8,u"Every estimate is per corpus, the participant is the resampling unit, and nothing is assumed normal. "
              u"\u03b4 = 0.03 is measured, not inherited.",fontsize=5.8,color=MUTE,va="center")

# ---- A: input ----
lane(12.0,14.0,"A \u2014 what goes in")
box(5,15.0,27,7.5,"Confirmation splits","seed 20261219, disjoint",BLUE,BLUEE,BLUET,BLUET)
box(35,15.0,27,7.5,"Participant predictions","after fusion by vote",GREY,GREYE)
box(65,15.0,30,7.5,"Twenty fresh seeds (G1)","same design, new folds",BLUE,BLUEE,BLUET,BLUET)
arrow(32,18.7,35,18.7)
note(24.5,"Screening (seed 20261119) chose the arms and supports no claim. No model is fitted again below this line: everything is re-analysis of archived predictions.")

# ---- B: per corpus ----
lane(28.0,15.5,"B \u2014 per corpus, per contrast")
box(5,31.0,28,8,"Bootstrap by participant","resample people, not recordings",TEAL,TEALE,TEALT,TEALT)
box(36,31.0,28,8,"Paired contrast","same folds, same participants",TEAL,TEALE,TEALT,TEALT)
box(67,31.0,28,8,"Randomisation test","exact label swaps \u2192 p",TEAL,TEALE,TEALT,TEALT)
arrow(33,35,36,35); arrow(64,35,67,35)
note(41.3,"Endpoint: participant macro F1. The bootstrap gives the interval, the permutation gives the p. Neither assumes a sampling distribution for macro F1.")

# ---- C: the band ----
lane(45.0,13.0,"C \u2014 the decision band, measured")
box(5,47.8,34,7.5,"Half-widths over 20 seeds","0.0021 to 0.0556 by corpus",PURP,PURPE,PURPT,PURPT)
box(43,47.8,24,7.5,u"\u03b4 = 0.03","one value, all corpora",PURP,PURPE,PURPT,PURPT)
box(71,47.8,24,7.5,"Fixed before use","never per corpus",GREY,GREYE)
arrow(39,51.5,43,51.5); arrow(67,51.5,71,51.5)
note(57.3,"A margin taken from each corpus's own noise would make the threshold depend on the data it judges, so one value is declared and used everywhere.")

# ---- D: decision rule ----
lane(60.0,36.0,"D \u2014 the decision rule: four outcomes, read from the 90 % interval")
mid=52.0; d=6.0
for xx,lab in ((mid-d,u"\u2212\u03b4"),(mid,"0"),(mid+d,u"+\u03b4")):
    ax.text(xx,64.6,lab,ha="center",va="center",fontsize=5.4,color=MUTE)
    ax.plot([xx,xx],[65.8,66.6],color=MUTE,lw=0.7)
ax.add_patch(Rectangle((mid-d,66.6),2*d,22.4,fc=PURP,ec="none",zorder=0))
ax.plot([mid,mid],[66.6,89.0],color=PURPE,lw=0.7,ls=(0,(2,2)),zorder=1)
rows=[(69.5,58.0,68.0,"superior",GRNE,u"lower bound clears +\u03b4"),
      (74.5,47.5,56.0,"equivalent",TEALE,"whole interval inside the band"),
      (79.5,36.0,45.5,"inferior",AMBE,u"upper bound falls below \u2212\u03b4"),
      (84.5,38.0,67.0,"inconclusive",REDE,"wider than the band: says nothing")]
for y,aa,bb,lab,col,expl in rows:
    ax.plot([aa,bb],[y,y],color=col,lw=1.6,solid_capstyle="butt",zorder=3)
    for e in (aa,bb): ax.plot([e,e],[y-0.8,y+0.8],color=col,lw=1.2,zorder=3)
    ax.plot([(aa+bb)/2],[y],marker="o",ms=2.6,color=col,zorder=4)
    ax.text(5.5,y,lab,ha="left",va="center",fontsize=5.9,color=col,weight="bold")
    ax.text(70.5,y,expl,ha="left",va="center",fontsize=5.1,color=MUTE)
note(91.6,u"Inconclusive is a statement about precision. It is never reported as equality, and it is not evidence of a difference either.",REDT,5.3)
note(94.3,u"Applied to both estimands: \u0394 dyn = minimap \u2212 static image, and \u0394 hand = minimap \u2212 kinematic83.",MUTE,5.3)

# ---- E: power ----
lane(98.0,36.0,"E \u2014 power, reported beside every null")
box(5,100.8,27,7,u"MDE\u2088\u2080 = 2.80 \u00d7 SE","what the corpus could see",GRN,GRNE,GRNT,GRNT)
box(36,100.8,28,7,u"required n = n (MDE/\u03b4)\u00b2","to resolve the margin",GRN,GRNE,GRNT,GRNT)
box(68,100.8,27,7,"Absence of evidence","vs evidence of absence",GREY,GREYE)
arrow(32,104.3,36,104.3)
hdr=["corpus","n",u"MDE\u2088\u2080",u"n to resolve \u03b4"]
cx=[7,40,55,72]
for c,tt in zip(cx,hdr): ax.text(c,112.0,tt,fontsize=5.3,color=MUTE,weight="bold",va="center")
ax.plot([5,95],[113.4,113.4],color="#DDDDDD",lw=0.6)
data=[("ParkinsonHW (clean)","51","0.127","908"),("Zhu et al.","58","0.109","765"),
      ("PaHaW","75","0.066","368"),(u"Drot\u00e1r\u2013Dobe\u0161","120","0.052","365"),
      ("DiaGraMo","273","0.038","447"),("Character Trajectories","853","0.006","30")]
yy=115.8
for r in data:
    for c,tt in zip(cx,r): ax.text(c,yy,tt,fontsize=5.3,color=INK,va="center")
    yy+=2.9
note(132.6,u"Five of the six cannot resolve \u03b4. The clinical corpora of this literature, at the sizes they are released in, are not instruments for effects of this size.")

# ---- F: multiplicity + across ----
lane(136.0,21.5,"F \u2014 multiplicity, and across the six corpora")
box(5,138.8,21,7,"Holm","family = 6 corpora",BLUE,BLUEE,BLUET,BLUET)
box(28,138.8,22,7,"Equivalence uncorrected","read from intervals",BLUE,BLUEE,BLUET,BLUET)
box(52,138.8,21,7,"Random effects","REML over six",TEAL,TEALE,TEALT,TEALT)
box(75,138.8,20,7,u"Pooled +0.017",u"\u03c4\u0302 0.031, I\u00b2 65 %",TEAL,TEALE,TEALT,TEALT)
note(148.6,u"Prediction interval [\u22120.078, +0.113]: what a seventh corpus of this format should be expected to give.")
note(151.3,u"Moderator by exact permutation over the 15 assignments six corpora allow \u2014 p cannot fall below 1/15 = 0.067, declared in advance.")
note(154.0,u"SD of the margin: 0.0372 between corpora, 0.0179 between seeds, 0.0369 between repeats. Two of three sources are the partition.")

# ---- G: ledger ----
lane(159.5,0.1,"")
ax.add_patch(FancyBboxPatch((2.5,159.5),44.5,10.8,boxstyle="round,pad=0,rounding_size=0.9",fc=GRN,ec=GRNE,lw=0.8,zorder=2))
ax.text(4.8,161.7,"Ledger: seven registered, three held",fontsize=5.8,color=GRNT,weight="bold",va="center",zorder=3)
ax.text(4.8,163.9,u"H10 heterogeneity  \u00b7  H12 moderator at its floor",fontsize=5.2,color=GRNT,va="center",zorder=3)
ax.text(4.8,166.1,u"H22 the margin over twenty partitions",fontsize=5.2,color=GRNT,va="center",zorder=3)
ax.add_patch(FancyBboxPatch((50.0,159.5),47.5,10.8,boxstyle="round,pad=0,rounding_size=0.9",fc=RED,ec=REDE,lw=0.8,zorder=2))
ax.text(52.3,161.7,"Four failed, and they carry the paper",fontsize=5.8,color=REDT,weight="bold",va="center",zorder=3)
ax.text(52.3,163.9,u"H1, H2 the task contrast, sign reversed",fontsize=5.2,color=REDT,va="center",zorder=3)
ax.text(52.3,166.1,u"H8 \u2014 why the baseline shares the descriptor",fontsize=5.2,color=REDT,va="center",zorder=3)
ax.text(52.3,168.3,u"H26 \u2014 the controls do not explain the margin",fontsize=5.2,color=REDT,va="center",zorder=3)

ax.add_patch(FancyBboxPatch((2.5,171.8),W-5,8.6,boxstyle="round,pad=0,rounding_size=0.9",fc=BLUE,ec=BLUEE,lw=0.8,zorder=2))
ax.text(4.8,174.0,"The four outcomes, assigned once at corpus level (addenda N and P1)",fontsize=5.8,color=BLUET,weight="bold",va="center",zorder=3)
ax.text(4.8,176.2,u"\u0394 dyn: Zhu superior  \u00b7  Character Trajectories equivalent  \u00b7  four inconclusive.   \u0394 hand: DiaGraMo inferior  \u00b7  Character Trajectories equivalent  \u00b7  four inconclusive.",fontsize=5.2,color=BLUET,va="center",zorder=3)
ax.text(4.8,178.4,u"Read on the confirmation partition, not on the twenty-seed means  \u00b7  Holm inside each family of six  \u00b7  required n from the generated table",fontsize=5.2,color=BLUET,va="center",zorder=3)

out="C:/Users/munif/doutorado/handwriting-acquisition-floor-paper/figures/stats-flow"
fig.savefig(out+".pdf"); fig.savefig(out+".png",dpi=220)
print("ok")
