import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

W, H = 100.0, 149.0
fig = plt.figure(figsize=(8.27, 11.69))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H)
ax.invert_yaxis(); ax.axis("off")

INK="#1b1b1b"; MUTE="#5e5e5e"; LINE="#8a8a8a"
BLUE="#E6F1FB"; BLUEE="#185FA5"; BLUET="#0C447C"
TEAL="#E1F5EE"; TEALE="#0F6E56"; TEALT="#085041"
PURP="#EEEDFE"; PURPE="#534AB7"; PURPT="#3C3489"
GREY="#F1F1F1"; GREYE="#9a9a9a"
RED="#FCEBEB";  REDE="#A32D2D";  REDT="#791F1F"
AMB="#FAEEDA";  AMBE="#854F0B";  AMBT="#633806"

def box(x,y,w,h,title,sub=None,fc=GREY,ec=GREYE,tc=INK,sc=MUTE,ts=6.4,ss=5.5,lw=0.7):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=0.9",
                                fc=fc,ec=ec,lw=lw,zorder=2))
    if sub:
        ax.text(x+w/2,y+h/2-h*0.19,title,ha="center",va="center",fontsize=ts,color=tc,weight="bold",zorder=3)
        ax.text(x+w/2,y+h/2+h*0.22,sub,ha="center",va="center",fontsize=ss,color=sc,zorder=3)
    else:
        ax.text(x+w/2,y+h/2,title,ha="center",va="center",fontsize=ts,color=tc,weight="bold",zorder=3)

def arrow(x1,y1,x2,y2,c=LINE,lw=0.8,style="-|>"):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=7,
                                 lw=lw,color=c,shrinkA=0,shrinkB=0,zorder=1))

def lane(y,h,label,fc="#FBFBFB"):
    ax.add_patch(Rectangle((2.5,y),W-5,h,fc=fc,ec="#E2E2E2",lw=0.6,zorder=0))
    ax.text(4.2,y+1.9,label,ha="left",va="center",fontsize=5.6,color=MUTE,
            weight="bold",zorder=1)

# ---------------- title ----------------
ax.text(4,5.2,"Do pen-dynamics image encodings transfer across handwriting corpora?",
        fontsize=9.2,color=INK,weight="bold",va="center")
ax.text(4,9.0,"Method, end to end. Baseline = the static image under the same descriptor. "
              "Two estimands, one frozen pipeline, every decision registered before the run.",
        fontsize=5.8,color=MUTE,va="center")

# ---------------- 1. corpora ----------------
lane(12.5,17.5,"1 — corpus screening")
box(5,16.5,16,7,"27 candidates","surveyed",GREY,GREYE)
box(24,16.5,22,7,"One criterion","per-sample x, y, t + clock",BLUE,BLUEE,BLUET,BLUET)
box(49,16.5,15,7,"8 obtained","by download",GREY,GREYE)
box(67,16.5,13,7,"7 qualify",None,GREY,GREYE)
box(83,16.5,12,7,"6 analysed","with endpoint",TEAL,TEALE,TEALT,TEALT)
for a,b in ((21,24),(46,49),(64,67),(80,83)): arrow(a,20,b,20)
ax.text(5,27.1,"Kept aside: SVC2004 renders and reads correctly but has no endpoint (verification only). "
               "NewHandPD rejected by the contract: no tip trajectory.",
        fontsize=5.3,color=MUTE,va="center")

# ---------------- 2. per recording ----------------
lane(32,16.5,"2 — per recording, no labels")
box(5,35.5,26,7.5,"Raw samples","x, y, t, pressure, tilt",GREY,GREYE)
box(34,35.5,30,7.5,"Normalise within recording","percentiles 5 / 95, label-free",BLUE,BLUEE,BLUET,BLUET)
box(67,35.5,28,7.5,"Two geometries","canvas-normalised / physical",GREY,GREYE)
arrow(31,39.2,34,39.2); arrow(64,39.2,67,39.2)
ax.text(5,46.6,"No statistic of the dataset and no class information reaches the renderer.",
        fontsize=5.3,color=MUTE,va="center")

# ---------------- 3. render ----------------
lane(51,19,"3 — rendering: nine encodings")
box(5,54.5,20,8,"Bare trace","ink only = BASELINE",TEAL,TEALE,TEALT,TEALT)
box(28,54.5,22,8,"Four single-signal","speed, pressure, tilt, altitude",PURP,PURPE,PURPT,PURPT)
box(53,54.5,20,8,"Four RGB triples","three signals at once",PURP,PURPE,PURPT,PURPT)
box(76,54.5,19,8,"Fixed parameters","canvas, stroke, colour map",GREY,GREYE)
ax.text(5,66.3,"Destructive controls, rendered identically: circular shift of the values along each stroke, and joint permutation within each stroke.",
        fontsize=5.3,color=MUTE,va="center")
ax.text(5,69.0,"Both preserve the ink, the colour histogram and every per-stroke marginal. Only the match between position and value is destroyed.",
        fontsize=5.3,color=MUTE,va="center")

# ---------------- 4. arms ----------------
lane(72,16,"4 — three arms, same folds")
box(5,75,28,8.5,"Static image","LPQ + SVM",TEAL,TEALE,TEALT,TEALT)
box(36,75,28,8.5,"Selected minimap","LPQ + SVM",PURP,PURPE,PURPT,PURPT)
box(67,75,28,8.5,"kinematic83","83 features + SVM",AMB,AMBE,AMBT,AMBT)
ax.text(5,86.6,"A fourth arm, a frozen ImageNet ResNet18 over the identical images, ran in the same step and is out of scope here: it is a second descriptor, not a second encoding.",
        fontsize=5.3,color=MUTE,va="center")

# ---------------- 5. protocol ----------------
lane(89.5,14,"5 — evaluation protocol")
box(5,92.5,21,8,"Participant is the unit","never the recording",BLUE,BLUEE,BLUET,BLUET)
box(29,92.5,21,8,"Nested CV","inner folds choose",GREY,GREYE)
box(53,92.5,20,8,"Selection in training","never on test",BLUE,BLUEE,BLUET,BLUET)
box(76,92.5,19,8,"Fusion by vote","per participant",GREY,GREYE)
ax.text(5,102.6,"Two stages on disjoint master seeds: screening 20261119 chooses the arms, confirmation 20261219 produces every number reported. G1 adds twenty fresh seeds per corpus.",
        fontsize=5.3,color=MUTE,va="center")

# ---------------- 6. estimands ----------------
lane(105.5,10.5,"6 — the two estimands")
box(5,108,43,6.8,u"\u0394 dyn  =  minimap \u2212 static image","same descriptor, same folds",PURP,PURPE,PURPT,PURPT,6.2,5.3)
box(52,108,43,6.8,u"\u0394 hand  =  minimap \u2212 kinematic83","how near to handcrafted",AMB,AMBE,AMBT,AMBT,6.2,5.3)

# ---------------- 7. statistics ----------------
lane(116.5,19.5,"7 \u2014 statistical analysis")
row1=[("Bootstrap","by participant"),("Randomisation","exact permutation"),("Holm","family = 6 corpora")]
row2=[(u"TOST vs \u03b4 = 0.03","four declared outcomes"),(u"MDE\u2088\u2080  \u2192  required n","power beside every null"),(u"Random effects",u"pooled, \u03c4\u0302, I\u00b2, prediction")]
for r,(row,yy,pal) in enumerate(((row1,119.3,(BLUE,BLUEE,BLUET)),(row2,127.3,(TEAL,TEALE,TEALT)))):
    x=5.0
    for i,(tt,ss) in enumerate(row):
        box(x,yy,28.5,6.6,tt,ss,pal[0],pal[1],pal[2],pal[2],6.0,5.1)
        if i: arrow(x-1.6,yy+3.3,x,yy+3.3)
        x+=30.2
arrow(19.2,125.9,19.2,127.3)
ax.text(5,135.2,u"Also: exact permutation of the registered task property over the 15 assignments six corpora permit (p cannot fall below 1/15 = 0.067),",fontsize=5.3,color=MUTE,va="center")
ax.text(5,137.6,u"and a variance decomposition over corpus, master seed and repeat.",fontsize=5.3,color=MUTE,va="center")

# ---------------- 8. gaps ----------------
ax.add_patch(FancyBboxPatch((2.5,139.3),W-5,8.4,boxstyle="round,pad=0,rounding_size=0.9",
                            fc=RED,ec=REDE,lw=0.8,zorder=2))
ax.text(4.5,141.5,"Open before submission (17 Dec 2026)",fontsize=5.8,color=REDT,weight="bold",va="center",zorder=3)
ax.text(4.5,143.8,u"Explainability section: the one \\gap left; its claim is to be agreed with the co-authors, and it cannot contradict \u201cnot explained here\u201d",
        fontsize=5.2,color=REDT,va="center",zorder=3)
ax.text(4.5,146.0,u"Authors only: authorship and order  \u00b7  CRediT  \u00b7  ethics wording  \u00b7  access route of each corpus  \u00b7  public home for the code and the protocol",
        fontsize=5.2,color=REDT,va="center",zorder=3)

out="C:/Users/munif/doutorado/handwriting-acquisition-floor-paper/figures/method-flow"
fig.savefig(out+".pdf"); fig.savefig(out+".png",dpi=220)
print("ok")
