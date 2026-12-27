from parts import *

def s11():  # Agentic browser: a window whose every pane opens on a different world; something small keeps watch
    a=Art(11); r=a.r; a.glaze(circle(800,450,700,390),'ochre',.42,ragged=70,soft=20,blooms=5,grad=smooth(10,120,np.minimum(YY,H-YY)))
    a.draft([(800,330,420),(800,330,540)],[[(800,10),(800,890)],[(180,330),(1420,330)]],a=.4)
    x0,x1,y0,y1=470,1130,330,745; arch=np.vstack([circle(800,330,330,265,a0=180,a1=360),[(x1,y1),(x0,y1)]]); fr=np.vstack([circle(800,330,372,307,a0=180,a1=360),[(x1+42,y1+36),(x0-42,y1+36)]])
    a.wash(fr+np.array([16,20]),'umber',.45,ragged=6,soft=12); solid_(a,fr,'umber',.75,vs=120); am=poly(arch)
    cols=[x0,683,917,x1]; cells=[(i,j) for j in range(2) for i in range(3)]; kinds=['moon','mount','city','sea','forest','sun']; G=[]
    for (i,j),k in zip(cells,kinds):
        yt,yb=(60,392) if j==0 else (414,y1); b=[(cols[i]+(9 if i else 0),yt),(cols[i+1]-(9 if i<2 else 0),yt),(cols[i+1]-(9 if i<2 else 0),yb),(cols[i]+(9 if i else 0),yb)]; m=poly(b)*am; G.append(b); a.lift(m); cx=(b[0][0]+b[1][0])/2
        w=lambda mm,c,kk,**z: a.wash(mm*m,c,kk,**{**dict(ragged=2,edge=.3),**z}); R=lambda y,am_,sc,s: under(ridge(y,am_,sc,s))
        if k=='moon': w(ONE,'night',1.3,ragged=0,edge=0); stars(a,1100,400,m); a.gouache(poly(circle(cx+20,240,34))*m,PAPER,1); a.gouache(poly(circle(cx+36,230,32))*m,C['night'],.96)
        elif k=='mount': w(ONE,'slate',.5,grad=smooth(300,60,YY)); w(poly(R(250,60,150,3)),'slate',.8); w(poly(R(310,40,120,4)),'indigo',.9)
        elif k=='city':
            w(ONE,'coral',.6,grad=smooth(80,380,YY)); hs=[[(x,400),(x,h),(x+q*.5,h-r.choice([0,24])),(x+q,h),(x+q,400)] for x,h,q in [(924,250,40),(960,200,34),(990,280,46),(1030,170,30),(1056,240,42),(1094,290,40)]]; w(many(hs),'violet',1.0,ragged=.6)
        elif k=='sea':
            w(ONE,'amber',.5,grad=smooth(600,430,YY)); a.gouache(poly(circle(cx,560,40))*m,C['coral'],.9); w((YY>560).astype(np.float32),'teal',.9); [w(poly(R(y,5,60,int(y))),'deep',.25) for y in (590,625,665,705)]
        elif k=='forest':
            w(ONE,'sage',.5); w(many([[(x,760),(x-26,760),(x,y),(x+26,760)] for x,y in zip(r.uniform(680,920,16),r.uniform(500,590,16))]),'moss',.8,ragged=1.5); w(many([[(x,760),(x-34,760),(x,y),(x+34,760)] for x,y in zip(r.uniform(680,920,9),r.uniform(570,650,9))]),'deep',.7,ragged=1.5)
        else: w(ONE,'coral',.55,grad=smooth(740,420,YY)); a.gouache(poly(circle(cx+20,520,48))*m,hexc('#fff3cf'),1); w(poly(R(640,26,190,8)),'ochre',.9); w(poly(R(690,20,150,9)),'rust',.8)
    outline(a,G,1.5,clip=am); outline(a,[arch,fr],2.2); outline(a,[circle(800,330,350,286,a0=180,a1=360)],.8,closed=False)
    sill=[(x0-78,y1+36),(x1+78,y1+36),(x1+92,y1+70),(x0-92,y1+70)]; solid_(a,sill,'umber',.95); outline(a,[sill],2)
    bx,by=1010,y1+38; P=[spline([(bx-34,by),(bx-38,by-36),(bx-22,by-78),(bx,by-94),(bx+20,by-80),(bx+36,by-36),(bx+36,by)],8,True),circle(bx-4,by-106,24,21),[(bx-25,by-112),(bx-23,by-142),(bx-6,by-125)],[(bx+17,by-112),(bx+16,by-142),(bx-2,by-125)]]
    T=spline([(bx+26,by-8),(bx+66,by-4),(bx+80,by+26),(bx+66,by+52)],8); a.sil(P,[(T[i],T[i+1],10-i*.2,10-i*.2) for i in range(len(T)-1)],120,'night',1.9); return a

def s12():  # Manga translator: bubbles lift off the page and change script as they float
    a=Art(12); r=a.r; a.glaze(circle(500,450,400,360),'coral',.3,ragged=60,soft=18,blooms=3); a.glaze(circle(1130,420,380,300),'teal',.3,ragged=60,soft=18,blooms=3)
    f=place(440,455,1,-.09); pg=f([(-290,-385),(290,-385),(290,385),(-290,385)]); a.wash(pg+np.array([14,18]),'umber',.5,ragged=4,soft=9); a.lift(poly(pg)); a.wash(pg,'ochre',.12,ragged=1); outline(a,[pg],1.6)
    boxes=[(-265,-360,265,-120),(-265,-100,-20,140),(0,-100,265,140),(-265,160,265,360)]; q=a.pen('night',1.2); ms=[]
    for b in boxes: ms.append(poly(f([(b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])])))
    p=a.pen('night',1.2); c0=f([(70,-240)])[0]
    for t in np.sort(r.uniform(0,6.283,230)): R=r.uniform(95,150); p.line([c0+np.array([np.cos(t),np.sin(t)])*R*[1.5,.75],c0+np.array([np.cos(t),np.sin(t)])*560],r.choice([.6,1.2,2.4]),.1)
    p.flush(ms[0]); a.wash(ms[1]*poly(circle(*f([(-130,10)])[0],72)),'red',1,ragged=1); wv=a.pen('night',1.2)
    for i in range(7): wv.line(f([(x,70+i*13-34*np.exp(-((x+150-i*9)/34)**2)) for x in np.linspace(-270,-10,60)]),1.6,.3)
    wv.flush(ms[1]); a.wash(ms[2],'night',1.15,ragged=.5,grad=smooth(-.35,.1,noise(60,5,4))); bolt=f([(150,-105),(80,20),(125,20),(70,145),(200,-15),(148,-15),(200,-105)]); a.gouache(poly(bolt)*ms[2],PAPER,1); outline(a,[bolt],1.6,'night',clip=ms[2])
    rn=a.pen('night',1.1); [rn.line(f([(x,160),(x-60,360)]),.8,.1) for x in np.arange(-260,330,11)]; rn.flush(ms[3]); hs=many([f(P) for P in ([(-60,360),(-60,270),(0,215),(60,270),(60,360)],[(80,360),(80,300),(125,255),(170,300),(170,360)])]); a.lift(hs*ms[3]); a.wash(hs*ms[3],'night',1.25,ragged=.4)
    outline(a,[f([(b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])]) for b in boxes],2.6,'night')
    def bub(x,y,s,t,mode,c,tail):
        g=place(x,y,s,t); e=g(np.vstack([circle(0,0,1,.74,n=70)[8:62]*[1,1]])); th=np.radians(tail); ov=circle(0,0,1,.74,n=120); k=int(tail/3)%120; ov=np.vstack([ov[:k],[(1.42*np.cos(th),1.12*np.sin(th))],ov[(k+9):]]) if k<111 else ov
        e=g(ov); a.wash(e+np.array([7,9]),'umber',.4,ragged=2,soft=6); a.lift(poly(e)); 
        if c: a.wash(e,c,.55,ragged=1,edge=.9)
        outline(a,[e],2.2); q=a.pen('night',1.2)
        if mode<.5:
            for cx in (-.42,0,.42):
                for cy in (-.38,-.02,.34):
                    if abs(cx)>.3 and abs(cy)>.3: continue
                    for _ in range(4):
                        u,v=cx+r.uniform(-.09,.09),cy+r.uniform(-.1,.1); L=r.uniform(.07,.15); q.line(g([(u-L,v),(u+L,v+r.uniform(-.02,.02))] if r.random()<.55 else [(u,v-L),(u+r.uniform(-.04,.04),v+L)]),1.7,.2)
        else:
            for cy,L in ((-.32,.5),(-.08,.68),(.16,.6),(.38,.36)): t0=np.linspace(-L,L,70); q.line(g(np.c_[t0,cy+.045*np.sin(t0*34+cy*9)*(np.sin(t0*9+cy*20)>-.75)]),1.6,.1)
        q.flush()
    bub(*f([(-150,-290)])[0],78,-.09,0,None,60); bub(*f([(170,200)])[0],82,-.09,0,None,120)
    bub(800,250,104,-.12,0,'coral',150); bub(870,560,92,.1,0,'amber',165); bub(1080,390,118,.05,1,'sage',160); bub(1330,230,112,-.07,1,'teal',150); bub(1330,600,128,.08,1,'teal',165)
    q=a.pen(a=.7); [q.line(spline(P,14),1,.3,dash=(7,8)) for P in ([(560,190),(640,150),(710,190)],[(690,640),(740,650),(790,600)],[(900,290),(940,330),(970,350)],[(960,520),(1000,490),(1010,470)],[(1190,340),(1220,310),(1240,280)],[(1160,470),(1190,520),(1220,550)])]; q.flush(); a.splat(1080,660,130,28,'teal',.7,6); return a

def s13():  # First post: a paper boat puts out to sea
    a=Art(13); r=a.r; hz=470; a.wash(ONE,'rose',.45,ragged=0,edge=0,grad=np.exp(-((YY-390+noise(240,3)*40)/90)**2)); a.wash(ONE,'amber',.75,ragged=0,edge=0,grad=np.exp(-((YY-hz)/70)**2)*np.exp(-((XX-1090)/480)**2)); a.wash(ONE,'slate',.45,ragged=0,edge=0,grad=smooth(.0,.7,noise(280,8,5))*smooth(380,120,YY)*smooth(20,140,YY),blooms=3)
    s=circle(1090,hz-20,82); a.lift(blur(poly(s),1)); a.wash(s,'amber',.8,ragged=1.5,edge=.9); outline(a,[s],1.2,'ochre'); sea=smooth(hz-1,hz+2,YY); a.lift(sea); a.wash(sea,'teal',.4,ragged=0,edge=0,blooms=5,var=.6)
    refl=np.exp(-((XX-1090)/(40+(YY-hz)*.35))**2)*sea*(np.sin(YY*.55+noise(30,4)*3)>-.1); a.gouache(blur(refl,1),C['amber'],.55)
    for i,(y,k) in enumerate(((505,.2),(545,.28),(595,.36),(655,.45),(730,.55),(815,.7))): R=ridge(y,5+i*3,130+i*45,30+i); a.wash(under(R),('teal','deep','teal','indigo','deep','indigo')[i],k,ragged=2,grad=.35+.65*mist(R,26+i*8),edge=.5); q=a.pen(a=.5+.1*i); q.line(R,.7+.12*i,.4); q.flush()
    bx,by,S=640,600,150; f=place(bx,by,S,-.06); hull=f([(-1.1,-.12),(1.1,-.12),(.62,.42),(-.62,.42)]); sail=f([(0,-1.02),(.5,-.12),(-.5,-.12)]); R=ridge(650,14,230,33); keep=1-poly(under(R))
    for P,c,k in ((sail,'ochre',.18),(hull,'ochre',.12)): m=poly(P)*keep; a.lift(m); a.wash(m,c,k,ragged=.5)
    a.wash(poly(f([(0,-1.02),(.5,-.12),(0,-.12)]))*keep,'slate',.45,ragged=.6); a.wash(poly(f([(0,-.12),(1.1,-.12),(.62,.42),(.1,.42)]))*keep,'slate',.35,ragged=.8); q=a.pen(a=1.25); [q.line(P,1.9,.35,closed=True) for P in (hull,sail)]; q.line(f([(0,-1.02),(0,-.12),(.62,.42)]),1,.2); q.line(f([(0,-.12),(-.62,.42)]),1,.2); q.line(f([(-1.1,-.12),(0,-.02),(1.1,-.12)]),1,.2); q.flush(keep)
    q=a.pen(a=.8); q.line(spline([(-10,790),(150,740),(320,730),(470,672)],20),1.7,.4,dash=(12,12)); [q.line(spline([(x-w,y-w*.35),(x-w*.4,y-w*.5),(x,y),(x+w*.4,y-w*.5),(x+w,y-w*.35)],8),1.4,.2) for x,y,w in ((330,200,26),(400,240,17),(280,262,13),(860,160,15))]; q.flush(); a.draft([(1090,hz-20,190),(1090,hz-20,290)],[[(1090,90),(1090,hz)]],a=.35); return a

def s14():  # Cody: the whole town asleep, one attic still working
    a=Art(14); r=a.r; night(a,900); stars(a,520,560); glow(a,1240,190,120,hexc('#cfd6ea'),.5); a.gouache(circle(1240,190,62),hexc('#f6edd6'),1); a.wash(poly(circle(1240,190,62))*(noise(34,5,4)>.25),'slate',.3,ragged=2,soft=2)
    a.draft([],[],a=.1); q=a.pen('gold',.5); q.line(circle(1240,190,120),.8,.2); q.line(circle(1240,190,178),.7,.2,dash=(10,8)); q.flush(light=True)
    def row(y,k,seed,wmin,wmax,hmin,hmax,special=None):
        rr=np.random.default_rng(seed); x=-30; H_=[]
        while x<W+20:
            w=rr.uniform(wmin,wmax); h=rr.uniform(hmin,hmax); H_.append((x,w,y-h,rr.uniform(.45,.85)*w*.6,rr.random())); x+=w*rr.uniform(.93,1.0)
        B=[]
        for x,w,t,rf,z in H_:
            B.append([(x,H+9),(x,t),(x-6,t+2),(x+w/2,t-rf),(x+w+6,t+2),(x+w,t),(x+w,H+9)])
            if z<.55: B.append([(x+w*.7,t-rf*.2),(x+w*.7,t-rf-14),(x+w*.7+15,t-rf-14),(x+w*.7+15,t-rf*.2)])
        m=many(B); a.lift(m,.35); a.wash(m,'night',k,ragged=1.2,var=.5,edge=.4); q=a.pen('slate',.55); [q.line(b[1:6],1.1,.3) for b in B if len(b)>5]; q.flush(light=True)
        win=[]
        for x,w,t,rf,z in H_:
            for i in range(max(int(w//46),1)):
                for j in range(3):
                    wx=x+w*(i+1)/(max(int(w//46),1)+1); wy=t+26+j*48
                    if wy<H-40: win.append([(wx-8,wy),(wx+8,wy),(wx+8,wy+22),(wx-8,wy+22)])
        a.gouache(many(win)*(1-0*m),C['indigo'],.55); return H_
    row(640,1.5,5,80,140,20,110); H2=row(760,2.0,8,120,190,10,120)
    bx,w,t,rf=610,330,430,170; big=[(bx,H+9),(bx,t),(bx-20,t+8),(bx+w/2,t-rf),(bx+w+20,t+8),(bx+w,t),(bx+w,H+9)]; ch=[(bx+w*.76,t-40),(bx+w*.76,t-rf+4),(bx+w*.76+34,t-rf+4),(bx+w*.76+34,t-10)]
    m=many([big,ch]); a.lift(m,.5); a.wash(m,'night',2.4,ragged=1,var=.4); outline(a,[big[1:6]],1.6,'slate',.8,closed=False)
    cx,cy=bx+w/2,t-26; o=circle(cx,cy,62); glow(a,cx,cy,120,'amber',.62); a.gouache(o,hexc('#ffd684'),1); g=gear(cx-10,cy+6,36,10,.2); g2=gear(cx+31,cy-26,19,8,.1); wm=poly(o); a.wash(poly(g)*wm,'night',2,ragged=.4); a.gouache(poly(circle(cx-10,cy+6,12))*wm,hexc('#ffd684'),1); a.wash(poly(g2)*wm,'umber',1.6,ragged=.4); a.gouache(poly(circle(cx+31,cy-26,6))*wm,hexc('#ffd684'),1); outline(a,[o],3,'night',2)
    beam=poly([(cx-50,cy+30),(cx+50,cy+30),(cx+240,H),(cx-240,H)]); a.gouache(blur(beam,20)*smooth(H,cy,YY)*.28,C['amber'],.6)
    a.gouache(many([[(x-15,y),(x+15,y),(x+15,y+42),(x-15,y+42)] for x in (bx+75,bx+165,bx+255) for y in (t+70,t+160,t+250)]),C['indigo'],.8)
    sm=blur(np.maximum.reduce([poly(circle(bx+w*.76+17+i*9+12*np.sin(i*.9),t-rf-14-i*18,8+i*3.4)) for i in range(11)]),6); a.gouache(sm*(.5+.5*noise(36,6,4)),hexc('#b9c0d4'),.55); row(890,2.4,12,130,210,30,95); return a

def s15():  # Database choice: a tree of hashes, three keys, one lock
    a=Art(15); r=a.r; a.glaze(circle(800,470,680,330),'slate',.32,ragged=70,soft=22,blooms=5,grad=smooth(10,120,np.minimum(YY,H-YY))); L=[(350,265),(650,265),(950,265),(1250,265)]; N=[(800,60),(500,155),(1100,155)]
    q=a.pen(a=1.); E=[(N[0],N[1]),(N[0],N[2]),(N[1],L[0]),(N[1],L[1]),(N[2],L[2]),(N[2],L[3])]; [q.line(e,1.5,.5) for e in E]; q.flush()
    for (x,y),c in zip(N+L,['rust','ochre','teal','slate','slate','slate','slate']): o=[(x-17,y-17),(x+17,y-17),(x+17,y+17),(x-17,y+17)]; solid_(a,o,c,.95,ragged=.8); outline(a,[o],1.6)
    a.draft([(950,500,190),(950,500,250)],[[(600,500),(1430,500)]],a=.4)
    def key(x,y,c,bow,teeth,k=1.):
        q=a.pen(a=1.); q.line([(x,282),(x,y-70)],1.2,.4); q.flush(); sh=[(x-9,y+44),(x+9,y+44),(x+9,y+330),(x-9,y+330)]; T=[[(x+7,y+h),(x+7+l,y+h),(x+7+l,y+h+17),(x+7,y+h+17)] for h,l in teeth]; col_=[(x-19,y+70),(x+19,y+70),(x+19,y+84),(x-19,y+84)]; P=[sh,col_]+T+bow[0]; m=many(P)
        for h in bow[1]: m=m*(1-poly(h))
        a.wash(np.roll(m,(9,8),(0,1)),'umber',.45,ragged=1,soft=5); a.lift(m); a.wash(m,c,k,ragged=.7,var=.7,vs=40,edge=1); a.wash(m*smooth(-2,8,(XX-x))*.7,'umber',.6,ragged=1,soft=2)
        import skimage.measure as ms; q=a.pen(a=1.25); [q.line(z[::3,::-1],1.7,.2) for z in ms.find_contours(m,.5) if len(z)>10]; q.flush()
    x=350; key(x,430,'rust',([circle(x,430-34,34),circle(x-33,430+16,34),circle(x+33,430+16,34),circle(x,430,30)],[circle(x,396,17),circle(x-34,447,17),circle(x+34,447,17)]),[(262,38),(290,26),(312,38)])
    x=650; key(x,430,'slate',([gear(x,425,72,12,.1)],[circle(x,425,42)]+[]),[(270,30),(304,46)],1.2)
    x=950; b=[rrect(x-58+i*0,368+i*33,x+58,368+i*33+24,8) for i in range(4)]+[rrect(x-12,360,x+12,500,3)]; glow(a,x,520,150,'amber',.45); key(x,430,'ochre',(b,[]),[(240,30),(264,48),(288,30),(312,44)],1.15)
    x,y=1250,520; q=a.pen(a=1); q.line([(x,282),(x,y-158)],1.2,.4); q.flush(); sk=np.vstack([circle(x,y-78,62,80,a0=180,a1=360),[(x+62,y),(x+38,y),(x+38,y-70)],circle(x,y-78,38,54,a0=360,a1=180),[(x-38,y),(x-62,y)]]); solid_(a,sk,'slate',1.2); outline(a,[sk],1.8); bd=rrect(x-105,y-20,x+105,y+170,26); a.wash(bd+np.array([9,10]),'umber',.45,ragged=2,soft=6); solid_(a,bd,'teal',1.1,blooms=2); outline(a,[bd,rrect(x-90,y-5,x+90,y+155,18)],2); kh=many([circle(x,y+58,21),[(x-10,y+68),(x+10,y+68),(x+18,y+122),(x-18,y+122)]]); a.gouache(blur(kh,9),C['amber'],.8); a.wash(kh,'night',2.2,ragged=.4); q=a.pen('red',.9); q.line(spline([(1010,690),(1090,730),(1170,690),(1235,600)],20),1.8,.3,dash=(12,10)); q.flush(); return a

def s16():  # Devlog 1: a barometer for the mood of the news
    a=Art(16); r=a.r; cx,cy,R=860,450,325; a.glaze(circle(860,450,560,370),'slate',.25,ragged=70,soft=22,blooms=3,grad=smooth(10,120,np.minimum(YY,H-YY)))
    P=[]
    for i in range(17):
        t=i/16; x=60+t*520+r.normal(0,26); y=180+520*t*(1-t)*1.5+r.normal(0,85)+80*t; s=r.uniform(44,74)*(1-.35*t); f=place(x,y,s,r.uniform(-.8,.8),r.uniform(.6,1)); sh=f([(-1,-.72),(0,-.80),(1,-.70),(.95,.72),(0,.64),(-.95,.75)]); a.wash(sh+np.array([6,8]),'umber',.3,ragged=2,soft=5); m=solid_(a,sh,('ochre','slate','rose')[i%3],.28); q=a.pen(a=1.05); q.line(sh,1.4,.4,closed=True); q.line(f([(-.8,-.5),(.8,-.5)]),2.6,.2); [q.line(f([(u,v),(u+.72,v)]),.7,.2) for u in (-.8,.06) for v in np.arange(-.3,.6,.13)]; q.line(f([(0,-.8),(0,.64)]),.7,.2); q.flush()
    a.wash(circle(cx+16,cy+20,R+22),'umber',.5,ragged=3,soft=12); ring=poly(circle(cx,cy,R+22,n=240)); a.lift(ring); face=poly(circle(cx,cy,R-24,n=240)); a.wash(ring*(1-face),'ochre',1.05,ragged=.5,edge=1.1,var=.6); a.wash(ring*(1-face)*smooth(-150,250,(XX-cx)+(YY-cy)),'umber',.7,ragged=.5); outline(a,[circle(cx,cy,q,n=240) for q in (R+22,R+6,R-24)],1.9)
    L=smooth(60,-190,XX-cx+noise(120,4)*70)*face; a.wash(L*(noise(130,7,5)>-.35),'slate',1.0,ragged=14,soft=9,blooms=2); a.wash(L*(noise(110,9,5)>.15),'indigo',.8,ragged=12,soft=10); g=np.exp(-np.hypot(XX-cx-150,YY-cy+70)/120)*face; a.wash(face*smooth(-40,150,XX-cx),'amber',.85,ragged=0,edge=0,grad=smooth(300,60,np.hypot(XX-cx-150,YY-cy+70)))
    sun=circle(cx+150,cy-70,44); a.lift(poly(sun)); a.wash(sun,'coral',.8,ragged=1); q=a.pen('rust',1.1); q.line(sun,1.5,.3); [q.line([(cx+150+np.cos(t)*56,cy-70+np.sin(t)*56),(cx+150+np.cos(t)*(82 if i%2 else 70),cy-70+np.sin(t)*(82 if i%2 else 70))],1.5,.2) for i,t in enumerate(np.linspace(0,6.283,17)[:-1])]; q.flush(); q=a.pen('night',.9); [q.line([(x,y),(x-9,y+30)],1,.1) for x,y in zip(r.uniform(cx-270,cx-70,60),r.uniform(cy-30,cy+170,60))]; q.flush(face)
    q=a.pen(a=1.2)
    for i in range(-60,61):
        t=np.radians(i*2.25-90); k=26 if i%10==0 else 15 if i%5==0 else 9; q.line([(cx+np.cos(t)*(R-32),cy+np.sin(t)*(R-32)),(cx+np.cos(t)*(R-32-k),cy+np.sin(t)*(R-32-k))],2 if i%10==0 else 1,.05)
    q.line(circle(cx,cy,R-32,a0=-225,a1=45,n=160),1,.1); q.flush(); f=place(cx,cy,1,np.radians(38)); nd=f([(0,-262),(11,-30),(7,62),(22,96),(0,84),(-22,96),(-7,62),(-11,-30)]); a.wash(nd+np.array([7,9]),'umber',.55,ragged=1,soft=4); solid_(a,nd,'red',1.2); outline(a,[nd],1.6); nd2=place(cx,cy,1,np.radians(-47))([(0,-215),(4,0),(-4,0)]); a.wash(nd2,'ochre',1.3,ragged=.4); solid_(a,circle(cx,cy,22),'ochre',1.1); outline(a,[circle(cx,cy,22),circle(cx,cy,7)],1.6); lp=circle(cx,cy-R-50,30); q=a.pen(a=1.2); q.line(lp,5,.2); q.flush(); return a

def s17():  # Devlog 2: the flat map stands up
    a=Art(17); r=a.r; a.glaze(circle(800,470,700,330),'teal',.25,ragged=70,soft=22,blooms=4,grad=smooth(10,120,np.minimum(YY,H-YY)))
    def P(u,v): k=int(min(u,3.999)); t=u-k; z=(t if k%2==0 else 1-t)*84; return np.array([170+u*318+v*-70+20,300+v*440-z+u*8])
    line=lambda uv:np.array([P(u,v) for u,v in resample(np.array(uv,float)*200,4)/200])
    a.wash(np.vstack([line([(0,0),(4,0)]),line([(4,1),(0,1)])])+np.array([14,34]),'umber',.6,ragged=6,soft=16); hgt=noise(120,17,5)
    for k in range(4):
        pn=np.array([P(k+.0001,0),P(k+.9999,0),P(k+.9999,1),P(k+.0001,1)]); m=solid_(a,pn,'sage',.5); a.wash(m*(hgt>.35),'moss',.45,ragged=3,soft=2); a.wash(m*(hgt<-.55),'ochre',.55,ragged=3,soft=2)
        if k%2: a.wash(m,'umber',.32,ragged=.5,edge=0)
        outline(a,[pn],1.8)
    sheet=many([np.array([P(k+.0001,0),P(k+.9999,0),P(k+.9999,1),P(k+.0001,1)]) for k in range(4)]); rv=line(spline([(-.0,.32),(.6,.42),(1.1,.25),(1.7,.5),(2.4,.62),(3.1,.45),(4,.7)],20)); q=a.pen('teal',1.); q.line(rv,9,.8); q.flush(sheet,opaque=.8)
    q=a.pen('sepia',.8); S=[[(0,.75),(4,.12)],[(.4,0),(.9,1)],[(1.5,0),(1.2,1)],[(2.1,0),(2.7,1)],[(3.5,0),(3.1,1)],[(0,.1),(2.2,1)],[(1.8,.05),(4,.95)]]; [q.line(line(s),3.4,.3) for s in S]; q.flush(opaque=.4); q=a.pen('gold',.0); q=Pen(a,PAPER,.9); [q.line(line(s),2.2,.3) for s in S]; q.flush(light=True)
    for u,v,s in [(2.25,.2,1),(2.45,.26,.8),(2.62,.17,1.15),(.25,.55,.8),(.42,.6,.95),(3.55,.32,.8),(3.72,.38,.7)]:
        x,y=P(u,v); s*=62; M=np.array([(x-s*.8,y),(x-s*.3,y-s*.7),(x,y-s*1.25),(x+s*.35,y-s*.6),(x+s*.8,y)]); solid_(a,M,'slate',.6); a.wash(np.array([M[2],M[3],M[4],(x+s*.1,y)]),'indigo',.8,ragged=1); a.gouache(np.array([M[2],(x-s*.15,y-s*.95),(x,y-s*.86),(x+s*.18,y-s*.92)]),PAPER,.9); outline(a,[M],1.4,closed=False)
    q=a.pen('moss',1); T=[]
    for u,v in zip(r.uniform(.05,3.95,60),r.uniform(.05,.95,60)):
        x,y=P(u,v)
        if hgt[int(y),int(x)]>.3: T.append([(x-8,y),(x,y-26),(x+8,y)])
    q.flush(); 
    if T: a.lift(many(T)); a.wash(many(T),'moss',1.1,ragged=.5); outline(a,T,.9)
    for i,(u,v,h,c) in enumerate([(.75,.3,150,'red'),(1.25,.68,130,'ochre'),(1.72,.22,185,'teal'),(2.35,.8,150,'coral'),(2.98,.36,190,'red'),(3.5,.72,140,'indigo')]):
        x,y=P(u,v); a.wash(circle(x+13,y+3,17,5),'umber',.9,ragged=1,soft=2); q=a.pen(a=1.2); q.line([(x,y),(x,y-h+30)],2,.1); q.flush(); solid_(a,circle(x,y-h+26,13),c,1.2); outline(a,[circle(x,y-h+26,13)],1.4); g=place(x+34,y-h-36,1); b=g(np.vstack([rrect(-44,-28,44,24,12)[:16],[(-14,24),(-32,48),(-34,22)],rrect(-44,-28,44,24,12)[16:]])); a.wash(b+np.array([5,6]),'umber',.35,ragged=1,soft=4); solid_(a,b,c,.3); outline(a,[b],1.6); q=a.pen(a=.9); [q.line(g([(-30,w),(l,w)]),1.4,.5) for w,l in ((-14,28),(-2,20),(10,6))]; q.flush()
    return a

def s18():  # Devlog 3: the adventure map
    a=Art(18); r=a.r; e=np.hypot((XX-790)/660,(YY-455)/350); h=1-e*1.02+noise(210,23,6)*.27; h2=h+0; land=(blur(h2.astype(np.float32),1.5)>.12); dt=cv2.distanceTransform((~land).astype(np.uint8),cv2.DIST_L2,5); lm=land.astype(np.float32); from skimage import measure
    a.wash(ONE,'teal',.42,ragged=0,edge=0,blooms=5); a.wash(ONE,'teal',.55,ragged=0,edge=0,grad=np.exp(-dt/46)*(1-lm)); q=a.pen('deep',.8)
    for d,w in ((8,1.),(19,.8),(33,.6),(50,.5)): [q.line(c[::4,::-1],w,.4) for c in measure.find_contours(dt,d) if len(c)>50]
    q.flush(); a.lift(lm); a.wash(lm,'ochre',.5,ragged=0,edge=1.2,blooms=4); a.wash(lm*(noise(150,31,4)>.1),'sage',.7,ragged=8,soft=7); q=a.pen(a=1.25); [q.line(c[::3,::-1],2.1,.4) for c in measure.find_contours(blur(lm,1.2),.5) if len(c)>30]; q.flush()
    ok=lambda x,y,m=26: 0<=int(y)<H and 0<=int(x)<W and cv2.erode is not None and h2[int(y),int(x)]>.12+m/900
    pts=[(cx+r.normal(0,72),cy+r.normal(0,34)) for cx,cy,n in ((640,330,16),(1010,560,12)) for _ in range(n)]
    for x,y in sorted(pts,key=lambda p:p[1]):
        if not ok(x,y,90): continue
        s=r.uniform(30,52); M=np.array([(x-s*.75,y),(x-s*.28,y-s*.75),(x,y-s*1.2),(x+s*.3,y-s*.66),(x+s*.75,y)]); solid_(a,M,'rose',.45); a.wash([M[2],M[3],M[4],(x+s*.12,y),(x+s*.04,y-s*.5)],'umber',.8,ragged=1); outline(a,[M],1.5,closed=False)
    pts=[(cx+r.normal(0,60),cy+r.normal(0,34)) for cx,cy,n in ((960,330,26),(560,590,28),(1180,420,14)) for _ in range(n)]; q=a.pen(a=1.); B=[]
    for x,y in sorted(pts,key=lambda p:p[1]):
        if ok(x,y,60): B.append(circle(x,y-13,9*r.uniform(.8,1.2),11,n=18)); q.line([(x,y),(x,y-6)],1.4,.1)
    a.lift(many(B)); a.wash(many(B),'moss',1.0,ragged=.8,var=.7,vs=30); [q.line(b,.9,.3,closed=True) for b in B]; q.flush()
    tr=spline([(330,560),(440,500),(520,440),(610,440),(720,470),(790,400),(870,430),(930,470),(1090,440),(1180,330)],20); q=a.pen('red',1.2); q.line(tr,3,.3,dash=(16,12)); [q.line([(1180-22,318-22*s),(1180+22,318+22*s)],5,.4) for s in (1,-1)]; q.flush(); hut=[(300,570),(300,540),(326,516),(352,540),(352,570)]; solid_(a,hut,'red',.9); outline(a,[hut],1.6)
    rose_(a,1420,730,95); sx,sy=230,250; f=place(sx,sy,62,-.05); H_=f([(-1.05,.15),(1.1,.1),(.75,.62),(-.7,.62)]); solid_(a,H_,'umber',1); S_=[f(spline([(x,-1.15),(x+w,-.7),(x,-.02)],8)) for x,w in ((-.55,.52),(.1,.62))]; [solid_(a,s,'coral',.35) for s in S_]; q=a.pen(a=1.2); q.line(H_,1.6,.3,closed=True); [q.line(s,1.4,.3,closed=True) for s in S_]; [q.line(f([(x,-1.35),(x,.14)]),1.8,.1) for x in (-.55,.1)]; q.flush(); q=a.pen('deep',.9)
    for x,y in zip(r.uniform(40,1560,120),r.uniform(40,870,120)):
        if dt[int(y),int(x)]>75 and np.hypot(x-1420,y-730)>120 and np.hypot(x-sx,y-sy)>105: q.line(spline([(x-20,y),(x-11,y-7),(x-2,y),(x+7,y-7),(x+17,y)],6),1.1,.2)
    q.flush(); return a

def s19():  # Devlog 4: a good hand
    a=Art(19); r=a.r; a.glaze(circle(800,450,640,350),'red',.26,ragged=70,soft=22,blooms=4,grad=smooth(10,120,np.minimum(YY,H-YY))); a.draft([(800,1080,640),(800,1080,860)],[[(800,20),(800,880)]],a=.4)
    for i,(ang,c) in enumerate(zip((-30,-10.5,9,28.5),('teal','rust','indigo','ochre'))):
        t=np.radians(ang); f=place(800,1090,1,t); g=lambda P,f=f:f([(x,y-640) for x,y in P]); cd=g(rrect(-148,-215,148,215,20)); a.wash(cd+np.array([-10,12]),'umber',.55,ragged=3,soft=9); a.lift(poly(cd)); a.wash(cd,'ochre',.1,ragged=.5); fr=g(rrect(-128,-195,128,195,12)); a.wash(poly(fr),c,.75,ragged=1,blooms=2,edge=.9,var=.6); q=a.pen(a=1.2); q.line(cd,2,.3,closed=True); q.line(fr,1.3,.3,closed=True); q.flush(); fm=poly(fr); cen=g([(0,0)])[0]; 
        a.gouache(poly(g(circle(0,0,100)))*fm,PAPER,.92); outline(a,[g(circle(0,0,100)),g(circle(0,0,108))],1.1)
        if i==0:   # a door opening for the first client
            d=g([(-34,62),(-34,-30)]+[tuple(p) for p in circle(0,-30,34,a0=180,a1=360,n=20)]+[(34,62)]); a.wash(d,'amber',1.1,ragged=.6); op=g([(-34,62),(-34,-34),(4,-14),(4,78)]); solid_(a,op,'umber',1); outline(a,[d,op],1.6); outline(a,[g(circle(-6,34,4))],1.6)
        if i==1:   # khoj: the map pin
            pn=g(np.vstack([circle(0,-22,46,a0=150,a1=390,n=40),[(0,76)]])); solid_(a,pn,'red',1.1); solid_(a,g(circle(0,-22,18)),'ochre',.3); outline(a,[pn,g(circle(0,-22,18))],1.8); outline(a,[g(circle(0,76,44,11))],1,closed=True)
        if i==2:   # cardify: a site becoming a card
            for k,(dx,dy,cc) in enumerate(((-26,-22,'coral'),(0,0,'teal'),(26,22,'amber'))): b=g(rrect(-44+dx,-32+dy,44+dx,32+dy,7)); solid_(a,b,cc,.8); q=a.pen(a=1.1); q.line(b,1.5,.2,closed=True); q.line(g([(-44+dx,-18+dy),(44+dx,-18+dy)]),1,.1); [q.dot(*g([(-36+dx+z*8,-25+dy)])[0],1.8) for z in range(3)]; q.flush()
        if i==3:   # the bubble that translates
            b=g(np.vstack([circle(0,-6,66,50,a0=130,a1=470,n=50),[(-44,64)]])); solid_(a,b,'coral',.6); outline(a,[b],1.9); q=a.pen('night',1.1); [q.line(g([(-38,v),(38-12*(v>5),v)]),2,.6) for v in (-24,-8,8)]; q.flush()
        q=a.pen(PAPER,.9); q.flush(light=True); st=lambda x,y,s:g([(x+s*(1 if z%2==0 else .42)*np.sin(z*np.pi/5),y-s*(1 if z%2==0 else .42)*np.cos(z*np.pi/5)) for z in range(10)]); S=[st(sx*104,sy*170,13) for sx in (-1,1) for sy in (-1,1)]+[st((z-1)*34,150,11) for z in range(3)]+[st((z-1)*34,-150,11) for z in range(3)]; a.gouache(many(S)*fm,PAPER,.92); outline(a,S,.8)
    return a

def s20():  # Devlog 5: the leaf was only the visible part
    a=Art(20); r=a.r; gy=300; R=ridge(gy,7,240,4); cloudsky(a,'slate','amber',gy-20,.35); soil=poly(under(R)); a.lift(soil)
    for y,c,k in ((gy,'ochre',.55),(430,'umber',.5),(590,'umber',.55),(740,'sepia',.5)): RR=ridge(y,16,260,int(y)) if y>gy else R; a.wash(under(RR),c,k,ragged=5,blooms=3,var=.55)
    st=[circle(r.uniform(20,1580),r.uniform(380,870),r.uniform(6,20),r.uniform(5,13),r.uniform(0,180),n=18) for _ in range(70)]; a.gouache(many(st),C['rose'],.35); outline(a,st,.8,k=.8); q=a.pen('sepia',.7); [q.dot(x,y,r.uniform(.8,2)) for x,y in zip(r.uniform(0,1600,600),r.uniform(330,890,600))]; q.flush(soil)
    segs=[]; tips=[]; X0=640
    def grow(p,t,L,w,d):
        n=max(int(L/16),2); P=[p]
        for i in range(n): t+=r.normal(0,.16); t+=(np.pi/2-t)*.02; p=(p[0]+16*np.cos(t),min(p[1]+16*abs(np.sin(t))+1,850)); P.append(p); segs.append((P[-2],P[-1],w*(1-.4*i/n),w*(1-.4*(i+1)/n)))
        if d==0 or w<1.4: tips.append(p); return
        for _ in range(r.choice([2,2,3])): grow(p,t+r.normal(0,.62),L*r.uniform(.6,.88),w*.58,d-1)
    for t in (.28,.7,1.2,1.62,2.1,2.55,2.9): grow((X0+r.normal(0,5),gy+4),t,150,13,5)
    m=np.zeros((2*H,2*W),np.uint8); [cv2.line(m,(round(p[0]*32),round(p[1]*32)),(round(q_[0]*32),round(q_[1]*32)),255,max(1,round(w0*2)),cv2.LINE_AA,4) for p,q_,w0,w1 in segs]; m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)/np.float32(255); a.wash(np.roll(m,(3,3),(0,1)),'sepia',.9,ragged=0,soft=1.5); a.gouache(m,hexc('#f1dfbd'),.96); a.wash(m,'ochre',.35,ragged=0,edge=.8)
    ic=[(255,560,'teal'),(480,735,'amber'),(790,760,'coral'),(1010,620,'slate')]
    for i,(x,y,c) in enumerate(ic):
        o=circle(x,y,56); glow(a,x,y,60,'amber',.3); a.lift(poly(o)); a.wash(o,c,.4,ragged=1.5); outline(a,[o],1.8); f=place(x,y,1)
        if i==0: d=f(np.vstack([circle(0,10,21,a0=-20,a1=200,n=24),[(0,-34)]])); solid_(a,d,'teal',1.2)
        if i==1: d=f(circle(0,0,18)); solid_(a,d,'rust',1); q=a.pen('rust',1.2); [q.line([(x+np.cos(t)*25,y+np.sin(t)*25),(x+np.cos(t)*38,y+np.sin(t)*38)],2.2,.1) for t in np.linspace(0,6.283,11)[:-1]]; q.flush()
        if i==2: d=f(circle(0,0,28)); solid_(a,d,'ochre',1.2); outline(a,[f(circle(0,0,20)),f([(-6,-10),(6,-10),(6,10),(-6,10)])],1.3)
        if i==3: d=f([(-26,26),(-26,-4),(0,-30),(26,-4),(26,26)]); solid_(a,d,'rust',.9); outline(a,[f([(-6,26),(-6,8),(6,8),(6,26)])],1.2)
        outline(a,[d],1.6)
    blades(a,X0,gy+6,11,215,150,'moss',15); lm=lens(a,770,165,88,.62,190); a.wash(lm,'sage',.4,ragged=.5); L=spline(place(770,165,1,-.5)([(-150,20),(-60,-52),(60,-50),(150,0),(60,46),(-60,50)]),12,True); lf=poly(L)*lm; a.lift(lf); a.wash(lf,'moss',1.0,ragged=.6,var=.7,vs=40); q=a.pen(a=1.1); f=place(770,165,1,-.5); q.line(f([(-150,10),(150,0)]),2.2,.3); [q.line(f([(u,4),(u+34,s*44)]),1.1,.3) for u in range(-110,110,26) for s in (-1,1)]; q.line(L,1.6,.3,closed=True); q.flush(lm); a.wash(many([circle(770+x,165+y,z) for x,y,z in ((-24,-16,9),(22,14,12),(34,-28,6),(-8,30,6))])*lm,'rust',1.1,ragged=2)
    a.gouache(poly(np.vstack([circle(770,165,76,a0=190,a1=255),circle(770,165,66,a0=255,a1=190)]))*lm,PAPER,.55); q=a.pen(a=1.1); q.line(R,1.7,.5); [q.line([(x,y+2),(x+r.uniform(-5,5),y-r.uniform(8,20))],1,.3) for x,y in zip(R[::4,0],R[::4,1])]; q.flush(); return a
