import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W,H,CX=900,1600,450
STEEL=(150,158,170); DARK=(72,74,84); IRON=(105,108,118); WOOD=(98,62,36); LEATHER=(62,40,30); CLOTH=(178,160,128); GOLD=(214,165,55); BLACK=(34,32,36)
rng=np.random.default_rng(7)

class A:
    def __init__(s): s.im=np.zeros((H,W,4),np.float32)
    def part(s,pts,col,mat='metal',ell=None):
        m=Image.new('L',(W,H)); d=ImageDraw.Draw(m)
        if ell: d.ellipse(ell,fill=255)
        else: d.polygon(pts,fill=255)
        M=np.array(m)>127
        ys,xs=np.nonzero(M)
        if not len(ys): return
        x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        X,Y=np.meshgrid(np.arange(W),np.arange(H))
        if mat=='sphere':
            cx,cy=(x0+x1)/2,(y0+y1)/2; nx=(X-cx)/((x1-x0)/2); ny=(Y-cy)/((y1-y0)/2)
            nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1)); lum=0.35+0.85*np.clip(-nx*0.55-ny*0.55+nz*0.62,0,1)+0.35*np.clip(-nx*0.45-ny*0.45+nz*0.77,0,1)**12
        else:
            left=np.where(M.any(1),M.argmax(1),0); right=np.where(M.any(1),W-1-M[:,::-1].argmax(1),1)
            t=np.clip((X-left[:,None])/np.maximum(right-left,1)[:,None],0,1)
            lum={'metal':np.interp(t,[0,.18,.32,.5,.75,.92,1],[.8,1.05,1.5,1.0,.72,.6,.9]),
                 'glow':np.interp(t,[0,.5,1],[.95,1.3,.95]),
                 }.get(mat,np.interp(t,[0,.3,.7,1],[.8,1.25,.82,.55]))
        noise=np.array(Image.fromarray((rng.random((H//14+1,W//14+1))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC),np.float32)/255-.5
        lum=lum+noise*(.28 if mat in('metal','sphere') else .18)
        if mat=='wood': lum+=0.14*np.sin(X/6.0+3*np.sin(Y/90.0))
        if mat=='wrap': lum*=np.where(((Y+X*0.6)%34)<7,0.6,1.0)
        # bevel: light on upper-left edges, shade on lower-right
        if mat!='glow':
            k=9
            lum=np.where(M&~np.roll(M,(k,k),(0,1)),lum*1.35,lum)
            lum=np.where(M&~np.roll(M,(-k,-k),(0,1)),lum*0.6,lum)
        rgb=np.clip(np.array(col,np.float32)*lum[...,None],0,255)
        s.im[M,:3]=rgb[M]; s.im[M,3]=255
    def shaft(s,y0,y1,w,col,mat='wood'): s.part([(CX-w,y0),(CX+w,y0),(CX+w,y1),(CX-w,y1)],col,mat)
    def band(s,y,w,col=IRON,h=34): s.part([(CX-w,y),(CX+w,y),(CX+w,y+h),(CX-w,y+h)],col)
    def ball(s,x,y,r,col,mat='sphere'): s.part(None,col,mat,ell=(x-r,y-r,x+r,y+r))
    def spike(s,x,y,a,length,w,col=STEEL):
        dx,dy=math.cos(a),math.sin(a); tip=(x+dx*length,y+dy*length); l=(x-dy*w,y+dx*w); r=(x+dy*w,y-dx*w)
        s.part([l,tip,(x,y)],tuple(min(255,int(c*1.2)) for c in col)); s.part([(x,y),tip,r],tuple(int(c*.7) for c in col))
    def both(s,pts,col,mat='metal'):
        s.part(pts,col,mat); s.part([(2*CX-x,y) for x,y in pts],col,mat)
    def line(s,pts,col,w):
        for p,q in zip(pts,pts[1:]):
            a=math.atan2(q[1]-p[1],q[0]-p[0]); nx,ny=-math.sin(a)*w,math.cos(a)*w
            s.part([(p[0]+nx,p[1]+ny),(q[0]+nx,q[1]+ny),(q[0]-nx,q[1]-ny),(p[0]-nx,p[1]-ny)],col,'glow')

def P(*a): return [(CX+a[i],a[i+1]) for i in range(0,len(a),2)]

def gravemaw(s):
    s.shaft(380,1480,24,(84,54,40)); s.shaft(960,1360,30,CLOTH,'wrap'); s.band(380,40); s.band(1455,40,IRON,70)
    s.part(None,IRON,'metal',ell=(CX-52,1505,CX+52,1595)); s.im[1530:1570,CX-24:CX+24]=0
    for i in range(14): s.spike(CX+math.cos(i*math.tau/14)*130,250+math.sin(i*math.tau/14)*130,i*math.tau/14,140,32,IRON)
    s.ball(CX,250,160,DARK)
    for x,y in((-70,210),(55,300),(40,170)): s.spike(CX+x,y,math.atan2(y-250,x),70,30,IRON)
    s.line(P(-60,150,-20,230,-70,300),(30,28,34),4)
def aurora_axe(s):
    s.shaft(330,1440,26,(52,105,190),'metal')
    for y in(520,900,1300): s.band(y,38,(190,210,230))
    s.both(P(-30,230,-150,200,-230,40,-330,170,-360,330,-310,470,-200,580,-235,450,-140,370,-30,400),(70,160,235))
    s.both(P(-230,40,-330,170,-360,330,-310,470,-200,580,-280,440,-300,320,-280,190),(225,248,255),'glow')
    s.part(P(0,30,55,150,38,280,70,420,30,500,48,620,0,690,-48,620,-30,500,-70,420,-38,280,-55,150),(165,190,215))
    s.part(P(0,1400,70,1460,0,1590,-70,1460),(170,200,225)); s.ball(CX,1475,26,(140,245,255),'glow')
    for i in range(70):
        x=random.choice((-1,1))*random.randint(90,260); y=random.randint(220,420); s.ball(CX+x,y,random.randint(3,7),(235,250,255),'glow')
def tidecaller(s):
    T=(50,150,150); s.shaft(440,1470,24,(32,105,115),'metal'); s.shaft(440,640,31,LEATHER,'wrap'); s.shaft(1200,1440,31,LEATHER,'wrap')
    s.both(P(0,420,-90,390,-190,370,-215,150,-160,160,-145,320,-70,335,0,360),T)
    s.shaft(120,430,27,T,'metal')
    for x,y in((0,20),(-188,90),(188,90)):
        s.part(P(x,y,x+62,y+150,x+20,y+115,x,y+140,x-20,y+115,x-62,y+150),(130,215,205))
    for y in(425,640,1180,1450): s.band(y,42,GOLD)
    s.part(P(0,1480,48,1530,0,1595,-48,1530),GOLD)
def barbed_bat(s):
    s.part(P(-30,1500,-30,1150,-88,520,-95,200,-60,140,60,140,95,200,88,520,30,1150,30,1500),(40,33,32),'wood')
    s.shaft(1180,1480,37,BLACK,'wrap'); s.ball(CX,1505,45,BLACK)
    for y in range(230,720,85):
        w=95 if y<520 else 80
        for side in(-1,1): s.spike(CX+side*(w-12),y,0 if side>0 else math.pi,90,20)
        s.spike(CX,y+40,-math.pi/2,45,22)
    for y in range(260,700,70): s.line(P(-95,y,0,y+45,95,y+5),(165,168,175),6)
def ironthorn(s):
    s.shaft(760,1490,32,(60,46,40)); s.shaft(1100,1470,39,BLACK,'wrap'); s.band(1480,52,DARK,80)
    s.part(P(-80,120,80,120,110,170,55,800,-55,800,-110,170),(52,50,56),'wood')
    for y in range(200,780,88):
        w=int(108-(y-170)*55/630)
        for side in(-1,1): s.spike(CX+side*(w-8),y,0 if side>0 else math.pi,100,22)
        s.spike(CX,y+44,-math.pi/2,55,26)
    s.band(770,68,IRON,50)
def prism_karambit(s):
    hues=[(225,60,150),(240,140,60),(220,220,80),(70,210,160),(60,140,230),(140,90,220)]
    pts=[(CX-20,760),(CX-70,620),(CX-70,450),(CX-10,290),(CX+120,160),(CX+310,90),(CX+160,230),(CX+90,370),(CX+80,520),(CX+90,760)]
    s.part(pts,(170,170,190))
    m=s.im[...,3]>0; idx=((np.indices((H,W))[0]*0.7+np.indices((H,W))[1])//75).astype(int)%6
    s.im[m,:3]=np.clip(s.im[m,:3]*np.array(hues,np.float32)[idx[m]]/150,0,255)
    s.part(P(-25,740,100,740,70,850,110,920,65,990,105,1060,60,1130,80,1250,-40,1260,-55,1000),BLACK,'wrap')
    for y in(820,1180): s.ball(CX+15,y,20,STEEL)
    s.ball(CX+10,1360,135,(150,120,220),'metal'); s.im[1285:1435,CX-65:CX+85][np.hypot(*np.mgrid[-75:75,-75:75])<72]=0
def runeforged_hammer(s):
    s.shaft(430,1490,30,DARK,'metal'); s.shaft(880,1430,38,BLACK,'wrap')
    for y in(860,1430): s.band(y,54,IRON,40)
    s.band(1490,45,IRON,60)
    s.part(P(-150,150,150,150,150,430,-150,430),DARK)
    s.both(P(-150,110,-190,80,-330,100,-360,140,-360,440,-330,480,-190,500,-150,470),IRON)
    s.part(P(-95,190,95,190,95,390,-95,390),(58,58,66))
    s.line(P(-70,215,70,365),STEEL,12); s.line(P(70,215,-70,365),STEEL,12)
    for x in(-70,70):
        for y in(215,365): s.ball(CX+x,y,27,STEEL)
    for x in(-260,260):
        for dx,dy in((1,1),(1,-1),(-1,1),(-1,-1)):
            s.line(P(x,290,x+dx*55,290+dy*35,x+dx*20,290+dy*90,x,290+dy*55),(210,215,225),7)
def soulreaper_scythe(s):
    s.shaft(140,1570,27,(58,44,56)); s.shaft(820,1010,35,LEATHER,'wrap')
    s.part(P(27,860,120,880,120,920,27,940),(70,54,62),'wood')
    s.part(P(10,150,-130,125,-280,180,-390,330,-430,520,-330,370,-220,290,-90,265,10,290),(100,112,128))
    s.line(P(-420,500,-330,350,-220,270,-80,240),(95,255,210),9)
    s.band(130,48,DARK,180); s.ball(CX,215,42,(110,255,215),'glow'); s.band(1540,36,DARK,50)
def cinderbrand(s):
    s.part(P(0,30,70,170,82,400,62,520,90,650,72,1080,-72,1080,-90,650,-62,520,-82,400,-70,170),(170,62,34))
    s.line(P(0,120,-14,330,12,520,-10,760,8,1060),(255,170,40),17); s.line(P(0,330,55,430),(255,190,60),7); s.line(P(0,720,-60,830),(255,190,60),7)
    s.both(P(0,1060,-90,1080,-250,1010,-190,1110,-70,1160,0,1165),(120,90,48))
    s.shaft(1150,1430,32,(92,30,22),'wrap'); s.ball(CX,1490,66,DARK); s.ball(CX,1120,32,(255,120,30),'glow')
def stormpike(s):
    s.shaft(300,1530,19,(120,76,44)); s.shaft(850,1100,26,LEATHER,'wrap')
    s.part(P(0,10,62,200,28,330,-28,330,-62,200),(225,205,110))
    s.both(P(-20,300,-110,250,-125,150,-75,240,-20,265),GOLD)
    for y in(330,390,1500): s.band(y,31,GOLD)
    s.line(P(-60,450,20,400,-25,370,45,300),(255,252,180),5)
    for i in range(6): s.line(P(24,410+i*12,60+i*5,520+i*34),(60,90,190),5)
def venomfang(s):
    s.part(P(10,80,90,330,35,520,95,720,70,960,-60,960,-30,760,-85,560,-20,360),(110,160,95))
    s.line(P(12,150,45,330,-5,520,40,730,8,940),(150,255,60),13)
    s.both(P(0,940,-90,950,-210,880,-150,1000,-50,1040,0,1040),(88,48,110))
    s.shaft(1040,1370,48,(45,62,36),'wrap'); s.ball(CX,1430,68,(140,215,40),'sphere')
def voidedge(s):
    c=lambda y:CX+120*((1150-y)/1100)**2
    ys=list(range(130,1151,85))
    s.part([(c(30)+45,30)]+[(c(y)+42,y) for y in ys]+[(c(y)-36,y) for y in reversed(ys)],(78,60,112))
    s.line([(c(y)-24,y) for y in ys],(205,170,255),9)
    s.part(None,GOLD,'metal',ell=(CX-105,1150,CX+105,1200))
    s.shaft(1200,1550,34,(32,26,44),'cloth')
    for y in range(1215,1520,75): s.part(P(0,y,30,y+35,0,y+70,-30,y+35),(130,80,200))
    s.band(1550,42,GOLD,40)
def bloodthirst(s):
    s.part(P(-70,190,190,140,260,260,265,860,-70,900),(128,130,140))
    s.part(P(150,150,190,140,260,260,265,860,130,875),(190,195,205))
    s.line(P(248,280,252,840),(160,20,35),15)
    for x,y,r in((150,520,28),(200,640,36),(170,760,22),(225,420,18),(80,700,13)): s.ball(CX+x,y,r,(130,12,26),'glow')
    s.im[210:300,CX+80:CX+170][np.hypot(*np.mgrid[-45:45,-45:45])<34]=0
    s.shaft(880,1400,52,(88,52,34)); s.band(880,62,IRON,55)
    for y in(1030,1190,1330): s.ball(CX,y,18,STEEL)
def gale_glaive(s):
    s.shaft(520,1540,21,(70,128,108)); s.shaft(900,1180,28,CLOTH,'wrap')
    s.part(P(-40,520,-55,330,-10,150,130,20,110,200,125,330,65,440,45,520),(150,215,195))
    s.line(P(-32,480,-35,310,15,170,110,55),(240,255,250),9)
    s.part(P(-35,400,-170,330,-110,440,-40,470),(110,180,160))
    s.both(P(0,500,-70,520,-100,590,-30,560,0,570),GOLD); s.band(1540,30,GOLD,55)
def starfall(s):
    s.shaft(420,1540,25,(72,52,102)); s.shaft(880,1120,32,LEATHER,'wrap')
    for y in(440,860,1120,1520): s.band(y,42,GOLD)
    s.both(P(-15,440,-150,370,-190,230,-130,90,-70,60,-115,160,-135,250,-100,340,-15,380),GOLD)
    for a in range(8): s.spike(CX,235,a*math.pi/4,150 if a%2==0 else 95,26,(255,215,120))
    s.ball(CX,235,75,(255,160,90),'glow'); s.ball(CX-15,220,40,(255,245,200),'glow')

# id -> (painter, real length in metres, grip height as fraction from the top)
SIZES={'gravemaw':(1.2,.74),'aurora_axe':(1.6,.70),'tidecaller':(2.0,.66),'barbed_bat':(0.9,.84),'ironthorn':(1.1,.80),
 'prism_karambit':(0.3,.62),'runeforged_hammer':(1.3,.76),'soulreaper_scythe':(1.8,.58),'cinderbrand':(1.5,.81),'stormpike':(2.3,.61),
 'venomfang':(0.4,.76),'voidedge':(1.0,.86),'bloodthirst':(0.5,.70),'gale_glaive':(2.1,.65),'starfall':(1.4,.63)}
def render(k):
    random.seed(3); s=A(); globals()[k](s)
    img=Image.fromarray(s.im.astype(np.uint8),'RGBA')
    gy=SIZES[k][1]*H
    mark=Image.new('L',(W,H)); gx=CX+(15 if k=='prism_karambit' else 0)
    ImageDraw.Draw(mark).ellipse((gx-9,gy-9,gx+9,gy+9),fill=255)
    r=img.rotate(-45,Image.BICUBIC,expand=True); m=mark.rotate(-45,expand=True)
    box=r.getchannel('A').point(lambda a:255 if a>40 else 0).getbbox(); mb=m.getbbox()
    side=max(box[2]-box[0],box[3]-box[1])
    ox=(side-(box[2]-box[0]))//2-box[0]; oy=(side-(box[3]-box[1]))//2-box[1]
    sq=Image.new('RGBA',(side,side)); sq.paste(r,(ox,oy))
    out=sq.resize((128,128),Image.LANCZOS)
    a=np.array(out); solid=a[...,3]>100
    a[...,3]=np.where(solid,255,0)
    rim=solid&~(np.roll(solid,1,0)&np.roll(solid,-1,0)&np.roll(solid,1,1)&np.roll(solid,-1,1))
    a[rim,:3]=(a[rim,:3]*0.45).astype(np.uint8); a[~solid]=0
    grip=(((mb[0]+mb[2])/2+ox)/side*16-8, 8-((mb[1]+mb[3])/2+oy)/side*16)
    # sprite height along the diagonal, in model units, used to turn metres into scale
    ys,xs=np.nonzero(solid); u=(xs-ys)/math.sqrt(2)
    return Image.fromarray(a,'RGBA'), grip, (u.max()-u.min())/128

def display(grip,span,metres):
    def rot(v,deg_y,deg_z):
        z,y=math.radians(deg_z),math.radians(deg_y)
        x0,y0=v[0]*math.cos(z)-v[1]*math.sin(z), v[0]*math.sin(z)+v[1]*math.cos(z)
        return (x0*math.cos(y), y0, -x0*math.sin(y))
    out={}
    for view,base_t,base_s,rz,k in(('thirdperson',(0,4.0,0.5),0.85,55,1.0),('firstperson',(1.13,3.2,1.13),0.68,25,0.8)):
        s=max(0.25,min(3.0,metres/span*k)) if view=='thirdperson' else max(0.35,min(1.5,0.68*(metres**0.55)))
        a=rot((-5*base_s,-5*base_s),-90,rz); b=rot((grip[0]*s,grip[1]*s),-90,rz)
        t=[round(max(-80,min(80,base_t[i]+a[i]-b[i])),2) for i in range(3)]
        for hand,sign in(('right',1),('left',-1)):
            out[f'{view}_{hand}hand']={'rotation':[0,-90*sign,rz*sign],'translation':t,'scale':[round(s,3)]*3}
    return out
