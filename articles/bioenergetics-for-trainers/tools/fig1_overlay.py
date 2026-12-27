from PIL import Image, ImageDraw, ImageFont
import math
S=2  # supersample
base=Image.open('base_v3.png').convert('RGB')
W,H=1344,806
cv=Image.new('RGB',(W*S,H*S),'white')
cv.paste(base.resize((1344*S,756*S),Image.LANCZOS),(0,0))
d=ImageDraw.Draw(cv,'RGBA')
R='/usr/share/fonts/opentype/inter/Inter-Regular.otf'; B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; SB='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
def F(p,s): return ImageFont.truetype(p,int(s*S))
GOLD=(176,120,10); INK=(25,25,30); ORG=(214,110,30); BLU=(40,100,175); TEA=(20,125,115); GRY=(80,80,85)
def P(x,y): return (x*S,y*S)
def text(x,y,t,fn,col=INK,anchor='la'):
    d.text(P(x,y),t,font=fn,fill=col,anchor=anchor)
def tw(t,fn): return fn.getlength(t)/S
def panel(x,y,lines,accent,pad=8,w=None,alpha=225):
    hs=[fn.size/S*1.32 for t,fn,c in lines]
    ww=w or max(tw(t,fn) for t,fn,c in lines)+2*pad
    hh=sum(hs)+2*pad-4
    d.rounded_rectangle([P(x,y),P(x+ww,y+hh)],radius=8*S,fill=(255,255,255,alpha),outline=accent+(255,),width=2*S)
    yy=y+pad
    for (t,fn,c),h in zip(lines,hs):
        text(x+pad,yy,t,fn,c); yy+=h
    return (x,y,x+ww,y+hh)
def tag(x,y,t,fn,col=INK,pad=4,alpha=210,anchor='l'):
    w=tw(t,fn); h=fn.size/S
    x0 = x if anchor=='l' else (x-w if anchor=='r' else x-w/2)
    d.rounded_rectangle([P(x0-pad,y-pad),P(x0+w+pad,y+h+pad*0.6)],radius=4*S,fill=(255,255,255,alpha))
    text(x0,y,t,fn,col)
def tagm(x,y,lines,fn,col=INK,pad=4,alpha=210,anchor='l',lh=1.3):
    w=max(tw(t,fn) for t in lines); h=fn.size/S
    x0 = x if anchor=='l' else (x-w if anchor=='r' else x-w/2)
    d.rounded_rectangle([P(x0-pad,y-pad),P(x0+w+pad,y+h*lh*(len(lines)-1)+h+pad*0.6)],radius=4*S,fill=(255,255,255,alpha))
    for i,t in enumerate(lines):
        tx = x0 if anchor=='l' else (x0+w-tw(t,fn) if anchor=='r' else x0+(w-tw(t,fn))/2)
        text(tx,y+i*h*lh,t,fn,col)
def line(pts,col=INK,w=1.4):
    d.line([P(*p) for p in pts],fill=col,width=max(1,int(w*S)),joint='curve')
def dot(x,y,r=2.6,col=INK): d.ellipse([P(x-r,y-r),P(x+r,y+r)],fill=col)
def head(x,y,ang,col,L=11,Wd=6):
    a=math.radians(ang); bx,by=x-L*math.cos(a),y-L*math.sin(a)
    px,py=-math.sin(a),math.cos(a)
    d.polygon([P(x,y),P(bx+px*Wd,by+py*Wd),P(bx-px*Wd,by-py*Wd)],fill=col)
def bez(p0,p1,p2,n=40):
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]
def arrow(pts,col,w=3.2):
    line(pts,col,w); (x1,y1),(x0,y0)=pts[-1],pts[-2]
    head(x1,y1,math.degrees(math.atan2(y1-y0,x1-x0)),col)
def leader(lx,ly,tx,ty): line([(lx,ly),(tx,ty)],INK,1.3); dot(tx,ty)

# ---- title
text(190,16,'The Three Bioenergetic Systems in a Muscle Cell',F(B,27))
text(190,52,'How cytosolic and mitochondrial systems continuously rebuild ATP to power contraction',F(R,15),GRY)

# ---- anatomy labels
fl=F(R,13)
text(10,150,'Myofibrils',fl); text(10,166,'(contractile proteins)',F(R,11.5),GRY); leader(150,160,232,215)
text(10,230,'T-tubules',fl); leader(72,236,338,245)
text(10,330,'Cell membrane',fl); text(10,346,'(sarcolemma)',F(R,11.5),GRY); leader(104,338,187,380)
text(10,622,'Nuclei',fl); text(10,638,'(many per fiber)',F(R,11.5),GRY); leader(100,630,330,646); leader(100,630,600,646)
text(10,706,'Blood capillary',fl); text(10,722,'with red blood cells',F(R,11.5),GRY); leader(140,714,232,712)
tag(1205,88,'Mitochondria',fl,anchor='l'); leader(1220,104,1168,148)
tagm(1222,588,['Mitochondrion','(enlarged)'],F(R,12.5),anchor='l'); leader(1218,598,1112,568)

# ---- panels
ft=F(B,15); fs=F(R,12.5); fb=F(SB,12.5)
phos=panel(205,300,[('1. Phosphagen System (ATP-PC)',ft,ORG),('In cytosol \u00b7 Near myofibrils',fs,GRY),('PCr + ADP \u2192 Cr + ATP',fb,INK),('Instant ATP regeneration',fs,INK),('Small store runs low within seconds',fs,INK)],ORG)
gly=panel(205,410,[('2. Glycolytic System',ft,BLU),('In cytosol \u00b7 Does not require O\u2082',fs,GRY),('Glucose \u2192 G6P \u2192 2 Pyruvate',fb,INK),('Stored glycogen \u2194 G6P',fs,INK),('(glycogenolysis \u2194 glycogenesis)',F(R,11.5),GRY)],BLU)
oxi=panel(872,296,[('3. Oxidative System',ft,TEA),('Inside mitochondria \u00b7 Requires O\u2082',fs,GRY),('Slow rate \u00b7 High capacity',fs,INK)],TEA)

# ---- ATP-ADP cycle
cx,cy,r=625,445,62
def arcpts(a0,a1,n=40): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
d.ellipse([P(cx-r-22,cy-r-22),P(cx+r+22,cy+r+22)],fill=(255,255,255,170))
# left arc (splitting): from top (270) down left side to bottom (90): angles 250->110 going through 180
arrow(arcpts(250,110),ORG,3.4)
# right arc (rebuilding): bottom (70) up right to top (-70)
arrow(arcpts(70,-70),TEA,3.4)
text(cx,cy-36,'ATP',F(B,15),INK,'mm'); text(cx,cy+36,'ADP + Pi',F(B,14),INK,'mm')
text(cx,cy-8,'THE ATP\u2013ADP',F(B,11),GRY,'mm'); text(cx,cy+7,'CYCLE',F(B,11),GRY,'mm')
tagm(cx-r-26,cy-8,['ATP split','during contraction'],F(R,11.5),anchor='r')
tagm(cx+r+22,cy-52,['ATP rebuilt','by all 3 systems'],F(R,11.5),anchor='l')
# ATP to myofibrils
arrow([(cx,cy-r-20),(cx,292)],ORG,3.0); tag(cx+8,274,'powers contraction',F(R,11),anchor='l')
# system arrows into rebuilding arc
arrow(bez((phos[2],330),(700,320),(cx+r*0.55,cy-r*0.95)),ORG,2.6)
arrow(bez((gly[2],482),(560,560),(cx+r*0.45,cy+r*0.93)),BLU,2.6)
arrow(bez((912,528),(800,470),(cx+r+3,cy+10)),GOLD,2.8); tag(828,470,'ATP',F(B,11.5),GOLD,anchor='m')
arrow(bez((935,505),(760,250),(phos[2]+2,325)),GOLD,2.4); tagm(700,293,['ATP refills PCr','(creatine kinase)'],F(R,11),GOLD,anchor='m')

# ---- pyruvate route
fy=F(SB,12)
arrow(bez((gly[0]+125,gly[3]),(330,585),(560,585))+bez((560,585),(780,585),(893,535))[1:],BLU,2.8)
tag(420,571,'Pyruvate',F(B,12.5),BLU,anchor='m')
tag(770,566,'Pyruvate \u2192 Acetyl-CoA (PDH)',F(R,11.5),anchor='m')
arrow([(470,585),(470,612)],BLU,2.4)
tagm(482,597,['Lactate (LDH): always some, more as','glycolysis outpaces mitochondrial uptake'],F(R,11.5),anchor='l',lh=1.2)

# ---- inside mitochondrion
tag(1012,470,'Krebs cycle (matrix)',F(SB,12),TEA,anchor='m')
tagm(1050,545,['ETC + ATP synthase','on inner membrane (OXPHOS)'],F(SB,11.5),GOLD,anchor='m')
# fuel inputs from right
fin=F(R,12.5)
d.rounded_rectangle([P(1196,378),P(1342,486)],radius=8*S,fill=(255,255,255,225),outline=TEA+(255,),width=2*S)
text(1206,385,'Fuel inputs',F(B,12.5),TEA)
for y,t,tgt in [(420,'Pyruvate',(1075,462)),(442,'Fat (fatty acids)',(1078,472)),(464,'Lactate (via pyruvate)',(1080,482))]:
    text(1206,y-7,t,fin); arrow([(1196,y),tgt],TEA,2.2)
tag(1225,512,'Oxygen (O\u2082)',fin,anchor='l'); arrow([(1220,519),(1112,540)],TEA,2.2)

# ---- capillary exchange
arrow([(262,708),(262,610)],BLU,2.6); tag(272,604,'Glucose (GLUT4)',F(R,11.5),BLU,anchor='l')
arrow([(1000,706),(1000,621)],TEA,2.6); tag(1010,662,'O\u2082',F(R,12),TEA,anchor='l')

# ---- footer
d.rectangle([P(0,760),P(W,H)],fill=(236,240,246))
text(W/2,783,'ATP is not stored in bulk. It is rebuilt as fast as it is split. Pyruvate links glycolysis to mitochondrial oxidation or to lactate.',F(R,13.5),INK,'mm')
out=cv.resize((W,H),Image.LANCZOS); out.save('figure.png')
