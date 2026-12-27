from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, numpy as np, scipy.ndimage as ndi
S=2
R='/usr/share/fonts/opentype/inter/Inter-Regular.otf'; B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; SB='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
def F(p,s): return ImageFont.truetype(p,int(s*S))
INK=(25,25,30); BLU=(35,90,165); TEA=(20,110,105); GRY=(80,80,85); GOLD=(150,100,10)
OUT=(30,120,120); INN=(176,120,10); EDGE=(70,70,78)

CT,CB=40,748                  # close-up crop; it alone sets the canvas
W,H=1344,CB-CT
etc=Image.open('/mnt/user-data/uploads/a8b13f18-image.png').convert('RGB').crop((0,CT,1344,CB))
cv=etc.resize((W*S,H*S),Image.LANCZOS)
d=ImageDraw.Draw(cv,'RGBA')
def P(x,y): return (x*S,y*S)
def tw(t,fn): return fn.getlength(t)/S
def text(x,y,t,fn,col=INK,anchor='la'): d.text(P(x,y),t,font=fn,fill=col,anchor=anchor)
def tag(x,y,t,fn,col=INK,pad=4,alpha=215,anchor='l'):
    w=tw(t,fn); h=fn.size/S
    x0 = x if anchor=='l' else (x-w if anchor=='r' else x-w/2)
    d.rounded_rectangle([P(x0-pad,y-pad),P(x0+w+pad,y+h+pad*0.6)],radius=4*S,fill=(255,255,255,alpha))
    text(x0,y,t,fn,col); return x0,x0+w
def line(pts,col=INK,w=1.4): d.line([P(*p) for p in pts],fill=col,width=max(1,int(w*S)),joint='curve')
def badge(x,y,n,r=11):
    d.ellipse([P(x-r,y-r),P(x+r,y+r)],fill=INK); text(x,y+0.5,str(n),F(B,13),(255,255,255),anchor='mm')

# --- whole mitochondrion, opaque, no box, over the empty cytosol at upper left
sa=0.5; ox,oy=10,6
mito=Image.open('base_v3.png').convert('RGB').crop((880,370,1200,630))
mm=mito.resize((int(320*sa*S),int(260*sa*S)),Image.LANCZOS)
fill=mm.copy()
for c in [(0,0),(fill.size[0]-1,0),(0,fill.size[1]-1),(fill.size[0]-1,fill.size[1]-1)]:
    ImageDraw.floodfill(fill,c,(255,0,255),thresh=38)
a=np.array(fill); keep=~((a[:,:,0]==255)&(a[:,:,1]==0)&(a[:,:,2]==255))
lab,n=ndi.label(keep); sizes=ndi.sum(keep,lab,range(1,n+1)); keep=ndi.binary_fill_holes(lab==1+int(np.argmax(sizes)))
halo=ndi.binary_dilation(keep,iterations=int(3*S))
cv.paste(Image.new('RGB',mm.size,(255,255,255)),(int(ox*S),int(oy*S)),Image.fromarray((halo*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5)))
cv.paste(mm,(int(ox*S),int(oy*S)),Image.fromarray((keep*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0)))
d=ImageDraw.Draw(cv,'RGBA')
# --- tapered, color-coded expansion arrows
mpx=np.array(mm)                      # supersampled mitochondrion pixels
def to_cv(px,py): return (ox+px/S, oy+py/S)
# teal origin: the outer membrane at the right tip
ys,xs=np.nonzero(keep); tipx=xs.max(); tipy=int(ys[xs>=tipx-2].mean())
t0=to_cv(tipx-4*S,tipy)
# gold origin: the inner membrane just inside the lower edge, at column x=88
colx=int((88-ox)*S); col=np.nonzero(keep[:,colx])[0]; yb=col.max()
g0=None
for yy in range(yb,yb-40*S,-1):
    r,g,b_=mpx[yy,colx]
    if r>200 and g>150 and b_<150: g0=to_cv(colx,yy); break
print('origins',t0,g0)
TEAL=(20,110,105); GOLDA=(185,125,15)
def bezq(p0,p1,p2,n=60):
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]
def taper(p0,p1,p2,col,w0=1.5,w1=9,head_w=22,head_l=20):
    pts=bezq(p0,p1,p2)
    # stop the shaft where the head begins
    L=[0]
    for i in range(1,len(pts)): L.append(L[-1]+math.dist(pts[i],pts[i-1]))
    tot=L[-1]; k=max(i for i in range(len(pts)) if L[i]<=tot-head_l)
    left=[];right=[]
    for i in range(k+1):
        x,y=pts[i]; x2,y2=pts[min(i+1,len(pts)-1)]; x1,y1=pts[max(i-1,0)]
        a_=math.atan2(y2-y1,x2-x1); nx,ny=-math.sin(a_),math.cos(a_)
        w=(w0+(w1-w0)*(L[i]/(tot-head_l)))/2
        left.append((x+nx*w,y+ny*w)); right.append((x-nx*w,y-ny*w))
    d.polygon([P(*p) for p in left+right[::-1]],fill=col)
    bx_,by_=pts[k]; ex,ey=pts[-1]; a_=math.atan2(ey-by_,ex-bx_); nx,ny=-math.sin(a_),math.cos(a_)
    d.polygon([P(ex,ey),P(bx_+nx*head_w/2,by_+ny*head_w/2),P(bx_-nx*head_w/2,by_-ny*head_w/2)],fill=col)
taper(t0,(t0[0]+60,t0[1]+5),(250,128),TEAL)
taper(g0,(g0[0]-10,g0[1]+150),(104,402),GOLDA)

def Q(x,y): return (x, y-CT)
fl=F(R,14); fs=F(SB,14); fb=F(B,18)
x,y=Q(560,58); tag(x,y,'Cytosol',fs,GRY)
x,y=Q(312,165); tag(x,y,'Outer membrane',fs,OUT)
x,y=Q(300,285); tag(x,y,'Intermembrane space',fs,GRY)
x,y=Q(14,474); tag(x,y,'Inner membrane',fs,INN)
x,y=Q(14,705); tag(x,y,'Matrix',fs,GRY)
for X,Y,t in [(210,462,'I'),(362,508,'II'),(362,414,'Q'),(510,462,'III'),(642,397,'c'),(790,462,'IV')]:
    a_,b=Q(X,Y); text(a_,b,t,fb,INK,anchor='mm')
for X in (210,510,790):
    a_,b=Q(X,310); text(a_,b,'H⁺',F(B,16),BLU,anchor='mm')
a_,b=Q(650,300); tag(a_,b-8,'H⁺ builds up here',fl,BLU,anchor='m'); badge(a_-tw('H⁺ builds up here',fl)/2-18,b,2)
a_,b=Q(282,392); text(a_,b,'e⁻',F(SB,15),INK,anchor='mm')
a_,b=Q(575,392); text(a_,b,'e⁻',F(SB,15),INK,anchor='mm')
a_,b=Q(195,640); x0,_=tag(a_,b,'NADH → NAD⁺',fl,anchor='m'); badge(x0-16,b+8,1)
a_,b=Q(372,600); tag(a_,b,'FADH₂ → FAD',fl,anchor='m')
a_,b=Q(740,640); x0,_=tag(a_,b,'O₂ + 4 H⁺ + 4 e⁻ → 2 H₂O',fl,anchor='m'); badge(x0-16,b+8,4)
a_,b=Q(965,352); x0,_=tag(a_,b,'ATP synthase',fs,TEA,anchor='m'); badge(x0-16,b+8,3)
a_,b=Q(960,405); text(a_,b,'H⁺',F(B,16),BLU,anchor='mm')
a_,b=Q(925,700); tag(a_,b,'ADP + Pi → ATP',fl,anchor='r')
a_,b=Q(1158,72); tag(a_+6,b-8,'PCr to the cytosol',fl,anchor='l')
a_,b=Q(1000,268); tag(a_-4,b-8,'Creatine',fl,anchor='r')
a_,b=Q(1170,300); tag(a_,b,'Creatine kinase',fs,GOLD,anchor='l')
a_,b=Q(1238,184); tag(a_+14,b-8,'Channel',fl,anchor='l')
a_,b=Q(1250,452); tag(a_,b,'ATP out,',fl,anchor='l'); tag(a_,b+18,'ADP in',fl,anchor='l')

cv.resize((W,H),Image.LANCZOS).save('etc_figure3.png'); print(W,H)
