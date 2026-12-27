from engine import *

def fish(x,y,s,t):
    R=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]); f=lambda P:np.array(P)@R*s+(x,y)
    return f(spline([(.5,0),(.22,-.16),(-.15,-.13),(-.42,-.03),(-.42,.03),(-.15,.13),(.22,.16)],6,True)), f([(-.38,0),(-.7,-.18),(-.6,0),(-.7,.18)]), f

def s06():  # Memetic desire: a whole shoal bent toward one red sun, one fish leaving
    a=Art(6); r=a.r; cx,cy=1010,410; d=np.hypot(XX-cx,(YY-cy)*1.12); one=np.ones((H,W),np.float32); w=d+noise(190,3,5)*85
    keep=smooth(150,430,np.hypot(XX-240,YY-700)+noise(90,8)*45)
    a.wash(one,'amber',.95,ragged=0,edge=0,grad=smooth(430,60,w),blooms=3); a.wash((w<330).astype(np.float32),'coral',.5,ragged=22,soft=9,edge=.5,grad=smooth(40,240,w)); a.wash(((w>270)&(w<640)).astype(np.float32),'rust',.42,ragged=30,soft=22,edge=.4,blooms=3,grad=keep)
    a.wash((w>520).astype(np.float32),'slate',.75,ragged=30,soft=26,edge=.4,blooms=5,grad=keep); a.wash((w>740).astype(np.float32),'indigo',.7,ragged=30,soft=30,grad=keep)
    P=[]
    for _ in range(26000):
        x,y=r.uniform(-20,W+20),r.uniform(-20,H+20); q=np.hypot(x-cx,(y-cy)*1.12)
        if q<118 or np.hypot(x-240,y-700)<255: continue
        s=17+q*.047
        if all((x-u)**2+(y-v)**2>(.72*(s+z)/2*1.25)**2 for u,v,z,_,_ in P): P.append((x,y,s,q,np.arctan2(cy-y,cx-x)+.95-.35*np.exp(-q/160)))
    G={}; p=a.pen(a=1.05)
    for x,y,s,q,t in P:
        c=r.choice(['rust','red','ochre'],p=[.5,.3,.2]) if q<300 else r.choice(['rust','umber','indigo','ochre'],p=[.35,.2,.3,.15]) if q<520 else r.choice(['indigo','night','slate','umber'],p=[.45,.25,.2,.1])
        B,T,f=fish(x,y,s,t+r.normal(0,.09)); G.setdefault(c,[]).extend([B,T]); p.line(B,.8,.15,closed=True); p.line(T,.7,.15); e=f([(.33,-.03)])[0]; p.dot(*e,max(1,s*.03)); p.line(f([(.2,-.12),(.15,0),(.2,.12)]),.6,.1)
    for c,ps in G.items():
        m=np.zeros((H,W),np.float32)
        for q in ps: m=np.maximum(m,poly(q)) if len(ps)<1 else m
        mm=np.zeros((H,W),np.uint8); [cv2.fillPoly(mm,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4) for q in ps]; m=mm.astype(np.float32)/255
        a.lift(m,.6); a.wash(m,c,.95,ragged=.8,soft=.5,edge=.6,var=.6,vs=40)
    p.flush()
    o=circle(cx,cy,74); a.lift(poly(o)); a.wash(o,'red',1.1,ragged=3,var=.5,vs=60,blooms=1); a.wash(o,'coral',.4,ragged=2); a.draft([(cx,cy,74),(cx,cy,205),(cx,cy,345)],[[(cx,20),(cx,880)],[(560,cy),(1580,cy)]],a=.45)
    B,T,f=fish(250,705,190,np.pi-.22); m=poly(B,T); m=np.maximum(poly(B),poly(T)); a.lift(m); a.wash(m,'teal',1.05,ragged=1.5,var=.6,vs=60,edge=1,blooms=1); a.wash(poly(B)*smooth(-10,30,(YY-705)+(XX-250)*-.22),'deep',.4,ragged=4,soft=4)
    p=a.pen(a=1.2); p.line(B,1.9,.4,closed=True); p.line(T,1.6,.4); p.dot(*f([(.34,-.035)])[0],4.5); p.line(spline(f([(.22,-.14),(.15,0),(.22,.14)]),8),1.3,.2)
    for u in np.arange(-.3,.12,.075):
        for v in np.arange(-.09,.1,.05):
            if abs(v)<.12-.14*max(0,-u-.05): p.line(spline(f([(u,v-.024),(u-.03,v),(u,v+.024)]),6),.7,.1)
    [p.line(f([(-.58,k*.05),(-.67,k*.11)]),.7,.1) for k in (-1,0,1)]; p.flush()
    q=a.pen('teal',.7); [q.line(spline([(385+i*34,676-i*8+v),(430+i*36,668-i*9+v*1.3),(478+i*36,672-i*10+v*1.2)],10),1,.4,taper=.4) for i,v in ((0,-12),(0,18),(1,3))]; q.flush(); a.splat(170,560,60,16,'teal',.7,6); return a

def solid(kind):
    g=(1+5**.5)/2; ico=np.array([(0,s,t*g) for s in (1,-1) for t in (1,-1)]); ico=np.vstack([ico,ico[:,[1,2,0]],ico[:,[2,0,1]]])
    if kind=='ico': V=ico
    elif kind=='cube': V=np.array([(x,y,z) for x in (1,-1) for y in (1,-1) for z in (1,-1)],float)
    elif kind=='oct': V=np.vstack([np.eye(3),-np.eye(3)])
    else: V=np.vstack([[(x,y,z) for x in (1,-1) for y in (1,-1) for z in (1,-1)]]+[np.array([(0,s/g,t*g) for s in (1,-1) for t in (1,-1)])[:,k] for k in ([0,1,2],[1,2,0],[2,0,1])])
    V=V/np.linalg.norm(V[0]); D=np.linalg.norm(V[:,None]-V[None],axis=2); m=D[D>1e-6].min(); return V,[(i,j) for i in range(len(V)) for j in range(i) if D[i,j]<m*1.05]

def s07():  # Will of the universe: a lancer before geometry hung in the sky, the smith's forge lit
    a=Art(7); r=a.r; one=np.ones((H,W),np.float32); n1,n2=noise(300,2,6),noise(210,9,6); band=np.exp(-((YY-(620-XX*.34)+n1*90)/170)**2)
    a.wash(one,'slate',.9,ragged=0,edge=0,blooms=4); a.wash(one,'indigo',1.0,ragged=0,edge=0,grad=1.05-band*.65,blooms=6); a.wash(one,'night',.95,ragged=0,edge=0,grad=np.clip(1-band*1.2+n2*.3,0,1.2)*smooth(900,200,YY)); a.wash(one,'violet',.8,ragged=0,edge=0,grad=np.clip(band*(1+n2*.7),0,1.4))
    a.gouache(np.clip(band*.55+n2*.2-.35,0,1),hexc('#d9b8c4'),.5); a.gouache(np.exp(-((YY-770)/85)**2),C['coral'],.38); a.gouache(np.exp(-((YY-800)/45)**2),C['amber'],.35)
    S=[circle(r.uniform(0,W),r.uniform(0,730),min(r.lognormal(-.25,.55),3.4),n=10) for _ in range(900)]
    m=np.zeros((H,W),np.uint8); [cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4) for q in S]; m=m/np.float32(255); a.gouache(blur(m,3)*1.5,hexc('#cfd8ff'),.5); a.gouache(m,hexc('#fff6dc'),.95)
    sx,sy=1000,330; a.gouache(np.exp(-((XX-sx)**2+(YY-sy)**2)/(2*46**2)),hexc('#ffdf95'),.75); a.gouache(circle(sx,sy,19),hexc('#fff3cc'),1)
    p=a.pen('gold',.95); orb=[(105,'coral',8,40),(175,'teal',12,200),(262,'ochre',17,318),(372,'slate',25,150),(500,'rust',20,22)]
    for R,_,_,_ in orb: p.line(circle(sx,sy,R,R*.36,rot=-14,n=240),1.1,.2)
    for ang in range(0,360,6): p.line([circle(sx,sy,q,q*.36,rot=-14,n=361)[ang] for q in (500,512 if ang%30 else 526)],.8,0)
    A,B=circle(sx,sy,540,194,rot=-14,n=361)[[0,180]]; p.line([A,B],.7,.2,dash=(14,7))
    def draw(kind,x,y,s,ax,ay):
        V,E=solid(kind); Rx=np.array([[1,0,0],[0,np.cos(ax),-np.sin(ax)],[0,np.sin(ax),np.cos(ax)]]); Ry=np.array([[np.cos(ay),0,np.sin(ay)],[0,1,0],[-np.sin(ay),0,np.cos(ay)]]); Q=V@Rx@Ry
        for i,j in E: p.line([(x+s*Q[i,0],y+s*Q[i,1]),(x+s*Q[j,0],y+s*Q[j,1])],1.6 if Q[i,2]+Q[j,2]>0 else .7,.15)
        [p.dot(x+s*q[0],y+s*q[1],2.4) for q in Q if q[2]>0]
    draw('ico',240,190,92,.5,.4); draw('cube',470,110,52,.6,.7); draw('dod',1440,560,78,.4,.5); draw('oct',560,330,54,.5,.6)
    t=np.linspace(0,5.4*np.pi,260); q=3.1*np.exp(.2*t); p.line(np.c_[1420+q*np.cos(t+1),165+q*np.sin(t+1)],1.4,.1); p.flush(light=True)
    for R,c,s,ang in orb:
        x,y=circle(sx,sy,R,R*.36,rot=-14,n=361)[ang]; o=circle(x,y,s); a.gouache(o,PAPER,1); a.wash(o,c,.95,ragged=1,var=.7,vs=16); a.wash(poly(o)*smooth(-s*.4,s*.8,(x-XX)*np.sign(sx-x)*-1*-1),'night',.6,ragged=.5,soft=2)
        if s==25: k=a.pen('gold',1); k.line(circle(x,y,46,11,rot=-22),2,.1); k.flush(light=True,clip=1-poly(circle(x,y-9,24,18)))
    for y,am,sc,c,k in [(765,44,300,'indigo',1.0),(815,26,240,'night',1.0)]: R=ridge(y,am,sc,int(y)); a.wash(under(R),c,k,ragged=3,grad=.45+.55*mist(R,60))
    hl=ridge(868,6,260,4); hl[:,1]-=92*np.exp(-((hl[:,0]-370)/270)**2); a.wash(under(hl),'night',2.4,ragged=2)
    fx,fy=1230,858; walls=[(fx-95,fy+30),(fx-95,fy-72),(fx-120,fy-68),(fx,fy-150),(fx+42,fy-122),(fx+42,fy-178),(fx+72,fy-178),(fx+72,fy-100),(fx+120,fy-68),(fx+95,fy-72),(fx+95,fy+30)]; a.wash(walls,'night',2.6,ragged=1.5)
    door=np.vstack([circle(fx,fy-28,27,30,a0=180,a1=360),[(fx+27,fy+20),(fx-27,fy+20)]]); a.gouache(blur(poly(door),24)*1.7,C['amber'],.75); a.gouache(door,hexc('#ffd27a'),1); a.gouache(circle(fx+66,fy-46,8),hexc('#ffc566'),.9)
    a.sil([[(fx-15,fy+14),(fx+15,fy+14),(fx+5,fy+4),(fx+5,fy-4),(fx+20,fy-10),(fx-20,fy-10),(fx-8,fy-2),(fx-5,fy+4)]],(),40,'night',2.5,0)
    sm=blur(np.maximum.reduce([poly(circle(fx+58+i*8+8*np.sin(i*1.3),fy-190-i*17,6+i*3)) for i in range(9)]),5); a.gouache(sm*(.55+.45*noise(34,6,4))*smooth(fy-350,fy-185,YY),hexc('#b9b2cc'),.5)
    px=370; py=np.interp(px,hl[:,0],hl[:,1])+4; k=a.pen('ochre',.95); k.line([(px+52,py+2),(px+62,py-266)],2,.1); k.flush(light=True); a.gouache([(px+62,py-300),(px+70,py-262),(px+54,py-262)],hexc('#f3dfa6'),1)
    a.sil([spline([(px-10,py-138),(px-34,py-100),(px-78,py-22),(px-30,py-34),(px+4,py-20),(px+10,py-130)],8,True)],(),160,'night',2.6,0); a.person(px,py,168,arms=[(px+56,py-104)],c='night',k=2.8); return a

def s08():  # TigerBeetle: specimen plate, one wing case open on gears and ledgers
    a=Art(8); r=a.r; X=800; mir=lambda P:[(2*X-x,y) for x,y in P]
    a.glaze(circle(800,480,430,330),'ochre',.22,ragged=60,soft=16,blooms=3); a.draft([(800,500,395),(800,500,300)],[[(800,20),(800,885)],[(250,500),(1350,500)],[(250,330),(700,330)],[(250,815),(800,815)]],a=.5)
    p=a.pen(a=.7); p.line([(270,330),(270,815)],1,.1); [p.line([(270,y),(270+(16 if i%5==0 else 8),y)],.8,0) for i,y in enumerate(np.linspace(330,815,26))]; p.flush()
    legs=[[(668,292),(570,262),(500,160),(478,92),(452,70)],[(606,470),(480,452),(392,560),(350,628),(322,640)],[(640,650),(520,690),(462,806),(410,858),(380,862)]]
    for L in legs+[mir(l) for l in legs]:
        a.sil([],[(L[0],L[1],30,26),(L[1],L[2],20,11),(L[2],L[3],9,7),(L[3],L[4],7,4)],60,'night',1.15); a.sil([],[(L[1],L[2],9,5)],40,'rust',.6,.55)
        q=a.pen(a=1.1); d=np.subtract(L[2],L[1]); n=np.array([-d[1],d[0]])/np.hypot(*d)*np.sign((800-L[1][0])); [q.line([np.add(L[1],d*t),np.add(L[1],d*t)+n*13+d*.03],1.1,.1) for t in np.linspace(.3,.95,7)]; q.flush()
    half=[(800,338),(715,322),(640,362),(596,470),(598,600),(645,708),(722,782),(799,815)]; E=np.vstack([spline(half,14)]); em=poly(E); cav=em[:,::-1]; cav=np.roll(cav,1,1)
    ph=(YY-.30*(800-XX)*(1+.2*np.sin(YY/60))+noise(110,5,4)*13)/68; st=smooth(.02,.16,np.sin(ph*2*np.pi)-.12+.55*np.cos((XX-700)/100*1.2)*.45-.12)
    # open wing case: the same pattern, mirrored, foreshortened, swung on its hinge
    th=np.radians(-37); M1=np.array([[-1.,0,2*X],[0,1,0],[0,0,1]]); hg=(822,342); T=lambda x,y:np.array([[1,0,x],[0,1,y],[0,0,1.]]); Rm=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1]]); M=T(*hg)@Rm@np.diag([.62,1.02,1])@T(-800,-338)@M1
    wp=lambda m:cv2.warpAffine(m.astype(np.float32),M[:2],(W,H)); E2=(np.c_[E,np.ones(len(E))]@M.T)[:,:2]
    def case(m,s,ol,lit):
        a.lift(m); a.wash(m,'ochre',.75,ragged=.8,var=.45,edge=.8); a.wash(m,'rust',.75,ragged=.8,var=.6,blooms=2); a.wash(m*s,'night',1.55,ragged=2,soft=.8,edge=.8,var=.3); sh=np.clip(1-blur(m,34)*1.35,0,1)*m; a.wash(sh,'umber',.9,ragged=0,edge=0,soft=2)
        a.gouache(np.exp(-(((XX-lit[0])*np.cos(lit[2])+(YY-lit[1])*np.sin(lit[2]))/16)**2-((-(XX-lit[0])*np.sin(lit[2])+(YY-lit[1])*np.cos(lit[2]))/105)**2)*m,hexc('#fff1d2'),.42)
        k=a.pen(a=1.3); k.line(ol,2.4,.3,closed=True); k.flush()
    a.lift(cav); a.wash(cav,'umber',.95,ragged=1,edge=1,var=.5); a.wash(cav*np.clip(1-blur(cav,28)*1.25,0,1),'night',.9,ragged=0,edge=0)
    Gs=[(868,412,56,16,'ochre'),(944,474,44,13,'rust'),(862,512,40,12,'amber'),(938,566,50,15,'ochre'),(850,592,34,10,'rust'),(985,408,26,9,'amber'),(900,388,18,8,'rust')]
    for x,y,R,n,c in Gs:
        g=poly(gear(x,y,R,n,r.uniform(0,1)))*cav; a.wash(np.roll(g,(4,4),(0,1))*cav,'night',.8,ragged=0,soft=2); a.lift(g); a.wash(g,c,1.0,ragged=.4,var=.6,vs=24,edge=.8); q=a.pen(a=1.25); a.seed-=0
        q.line(gear(x,y,R,n,0),.01,0) if 0 else None
        import skimage.measure as ms; [q.line(k[::2,::-1],1.2,.1) for k in ms.find_contours(g,.5) if len(k)>8]; q.line(circle(x,y,R*.64),1,.1); q.line(circle(x,y,R*.2),1.2,.1); [q.line([(x+R*.2*np.cos(t),y+R*.2*np.sin(t)),(x+R*.64*np.cos(t),y+R*.64*np.sin(t))],1.6,.1) for t in np.linspace(0,2*np.pi,6)[:-1]+x]; q.flush(cav)
    for i,(y,w,c) in enumerate([(734,84,'indigo'),(706,96,'rust'),(678,90,'teal'),(650,100,'red')]):
        x=812+r.uniform(0,8); b=[(x,y),(x+w,y),(x+w,y+25),(x,y+25)]; m=poly(b)*cav; a.lift(m); a.wash(m,'ochre',.25,ragged=.3); a.wash(poly([(x,y),(x+w,y),(x+w,y+5),(x+10,y+5),(x+10,y+20),(x+w,y+20),(x+w,y+25),(x,y+25)])*cav,c,1.0,ragged=.3); q=a.pen(a=1.15); q.line(b,1.3,.2,closed=True); [q.line([(x+12,y+v),(x+w,y+v)],.5,.1) for v in (9,12,15,18)]; q.flush(cav)
    q=a.pen(a=1.3); q.line(np.array(mir(E)),2.4,.3,closed=True); q.flush()
    case(em,st,E,(668,520,.10)); case(wp(em),wp(st),E2,(1090,600,-.5)); q=a.pen(a=1); q.line([(792,345),(792,800)],1,.2); q.flush()
    pr=spline([(800,222),(712,226),(652,268),(640,322),(700,344),(800,350),(900,344),(960,322),(948,268),(888,226)],12,True); pm=poly(pr); ps=smooth(.1,.3,np.cos((np.abs(XX-800)+noise(60,6)*6)/31)*np.sin((YY-205)/38)+.1); case(pm,ps,pr,(745,270,1.35))
    hd=spline([(800,150),(752,158),(724,196),(735,232),(800,240),(865,232),(876,196),(848,158)],12,True); a.lift(poly(hd)); a.wash(hd,'night',1.35,ragged=.8,var=.5,vs=40); q=a.pen(a=1.2); q.line(hd,2,.3,closed=True)
    for s in (-1,1):
        f=lambda P:[(800+s*x,y) for x,y in P]; a.sil([],[(f([(20,152)])[0],f([(34,122)])[0],16,11),(f([(34,122)])[0],f([(12,104)])[0],11,4)],30,'night',1.4); e=circle(800+s*68,190,15,18); a.lift(poly(e)); a.wash(e,'red',1.1,ragged=.4); a.gouache(circle(800+s*63,184,4),PAPER,.9)
        q.line(spline(f([(56,164),(110,128),(168,120),(214,92)]),16),3,.3); [a.sil([],[(f([(214+i*5,92-i*3)])[0],f([(236+i*10,40+i*17)])[0],5,10)],24,'rust',1.0) for i in range(4)]
    q.flush(); a.splat(1230,250,70,16,'rust',.7,6); a.splat(400,760,60,12,'night',.5,5); return a

def leaf(x,y,s,t):
    R=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]); return spline(np.array([(0,0),(.3,-.2),(.65,-.17),(1,0),(.65,.17),(.3,.2)])@R*s+(x,y),6,True),np.array([(0,0),(.9,0)])@R*s+(x,y)

def s09():  # Evo2 + RLVR: a helix grown as a vine; most buds stay shut, a few are rewarded
    a=Art(9); r=a.r; t=np.linspace(0,1,700); ax=np.c_[90+1420*t,455-70*np.sin(t*np.pi*1.1)+60*t]; ph=t*2*np.pi*3.6+.7; A=96
    a.glaze(circle(820,470,700,190),'sage',.3,ragged=80,soft=26,blooms=4); a.glaze(circle(1050,380,300,170),'teal',.18,ragged=70,soft=20)
    for y,c,k in ((735,'slate',.35),(785,'sage',.6),(830,'moss',.6)): R=ridge(y,20,260,y); a.wash(under(R),c,k,ragged=5,grad=mist(R,60)*smooth(0,260,XX)*smooth(W,1250,XX),blooms=1)
    for x in (330,690,1050,1400):
        y0=np.interp(x,ax[:,0],ax[:,1])-150; b=[(x-7,y0),(x+7,y0),(x+8,835),(x-8,835)]; a.wash(b,'umber',.6,ragged=1.5); q=a.pen(); q.line([b[0],b[3]],1.1); q.line([b[1],b[2]],1.1); q.line([(x,y0+10),(x+1,820)],.5); q.flush()
    b=[(170,618),(1530,640),(1530,651),(170,629)]; a.lift(poly(b)); a.wash(b,'umber',.55,ragged=1.5); q=a.pen(); q.line(b[:2],1.1); q.line(b[2:],1.1); q.flush()
    s1=ax+np.c_[0*t,A*np.sin(ph)]; s2=ax-np.c_[0*t,A*np.sin(ph)]; z=np.cos(ph)
    def ribbon(S,sel,c,k):
        idx=np.where(sel)[0]
        for g in np.split(idx,np.where(np.diff(idx)>1)[0]+1):
            if len(g)<4: continue
            g=np.r_[g,g[-1]+1] if g[-1]<699 else g; w=6+5*np.abs(z[g]); d=np.gradient(S[g],axis=0); n=np.c_[-d[:,1],d[:,0]]/np.hypot(*d.T)[:,None]; U,L=S[g]+n*w[:,None],S[g]-n*w[:,None]; m=poly(np.vstack([U,L[::-1]])); a.lift(m); a.wash(m,c,k,ragged=.8,var=.6,vs=60,edge=.9); q=a.pen(a=1.1); q.line(U,1.4,.3); q.line(L,1.4,.3); q.flush()
    ribbon(s1,z<0,'slate',.7); ribbon(s2,z>=0,'slate',.7); pr=[('coral','teal'),('ochre','indigo')]
    for i in range(12,700,13):
        if abs(np.sin(ph[i]))<.22: continue
        u,v=s1[i],s2[i]; m=(u+v)/2; c=pr[r.integers(2)]; c=c[::r.choice([-1,1])]
        for p0,c0 in ((u,c[0]),(v,c[1])): b=[(p0[0]-3.6,p0[1]),(p0[0]+3.6,p0[1]),(m[0]+3.6,m[1]),(m[0]-3.6,m[1])]; bm=poly(b); a.lift(bm,.9); a.wash(bm,c0,.85,ragged=.6)
    ribbon(s1,z>=0,'teal',.85); ribbon(s2,z<0,'teal',.85)
    tv=a.pen('moss',1.1); sites=[]
    for i in np.linspace(15,685,46).astype(int):
        S,sg=((s1,1) if r.random()<.5 else (s2,-1)); up=np.sign(S[i,1]-ax[i,1]) or 1; x,y=S[i]; an=up*np.pi/2+r.uniform(-.7,.7); L=r.uniform(22,64); e=(x+np.cos(an)*L,y+np.sin(an)*L); tv.line(spline([(x,y),(x+np.cos(an)*L*.5+r.normal(0,8),y+np.sin(an)*L*.5),e],10),1.7,.3); sites.append((e,an))
    for _ in range(12): i=r.integers(30,670); x,y=s1[i]; u=np.linspace(0,1,50); s=r.choice([-1,1]); tv.line(np.c_[x+s*u*46+s*13*(1-u*.6)*np.sin(u*15),y+np.sign(y-ax[i,1])*u*26+13*(1-u*.6)*np.cos(u*15)-13],1,.1)
    tv.flush(); q=a.pen(a=1)
    Lm={'moss':[],'sage':[]}
    for (x,y),an in sites:
        for _ in range(r.integers(2,4)): B,v=leaf(x-np.cos(an)*r.uniform(5,30),y-np.sin(an)*r.uniform(5,30),r.uniform(24,46),an+r.uniform(-1.6,1.6)); Lm[r.choice(['moss','sage'])].append(B); q.line(B,.9,.2,closed=True); q.line(v,.6,.2)
    for c,ps in Lm.items():
        m=np.zeros((H,W),np.uint8); [cv2.fillPoly(m,[np.round(b*16).astype(np.int32)],255,cv2.LINE_AA,4) for b in ps]; m=m/np.float32(255); a.lift(m,.8); a.wash(m,c,.95,ragged=.8,var=.7,vs=36,edge=.8)
    q.flush(); bloom=[4,17,29,40]
    for i,((x,y),an) in enumerate(sites):
        if i in bloom:
            R=[62,54,72,52][bloom.index(i)]; q=a.pen(a=1.05)
            for lay,(n,s,k) in enumerate(((6,1.,.62),(5,.66,.8))):
                for j in range(n):
                    th=j*2*np.pi/n+lay*.5+x; P=np.array([(0,0),(.35,-.27),(.8,-.33),(1,-.1),(.95,.12),(.78,.33),(.35,.27)])*R*s; M=np.array([[np.cos(th),np.sin(th)],[-np.sin(th),np.cos(th)]]); B=spline(P@M+(x,y),7,True); m=poly(B); a.lift(m,.9); a.wash(m,'coral',k,ragged=1.2,var=.7,vs=30,edge=.9); a.wash(m*np.exp(-np.hypot(XX-x,YY-y)/(R*.33)),'red',.7,ragged=0,edge=0); k2=a.pen(a=.9); k2.line(B,1,.3,closed=True); [k2.line(np.array([(.3,v),(.75,v*2)])*R*s@M+(x,y),.5,.2) for v in (-.08,0,.08)]; k2.flush()
            a.wash(circle(x,y,R*.17),'ochre',1.2,ragged=1); [q.dot(x+np.cos(g)*R*.22,y+np.sin(g)*R*.22,1.7) for g in np.linspace(0,6.28,13)]; q.flush()
        elif i%2==0:
            B,v=leaf(x,y,24,an); b=np.array(B); m=poly(b); a.lift(m); a.wash(m,'coral' if r.random()<.35 else 'grey',.75,ragged=.5); G,_=leaf(x-np.cos(an)*3,y-np.sin(an)*3,14,an); a.wash(G,'moss',.9,ragged=.4); q=a.pen(); q.line(b,1,.2,closed=True); q.flush()
    fx,fy=sites[4][0]; q=a.pen(a=1.25); lx,ly=fx+95,fy+130; rl=lambda t,o:(lx+o+(1-t)*70*np.sign(o),ly+(840-ly)*(1-t))
    for o in (-20,20): b=[rl(0,o),rl(1.04,o)]; a.sil([],[(b[0],b[1],8,7)],40,'umber',1.2)
    for t0 in np.linspace(.07,.97,8): a.sil([],[(rl(t0,-20),rl(t0,20),6,6)],40,'umber',1.2)
    a.person(lx-4,ly+58,178,arms=[(fx+22,fy+26)],hat=True,flip=-1,step=.02,k=1.5); a.draft([(1050,430,330)],a=.35); return a

def s10():  # Working hard: one furrow at a time
    a=Art(10); r=a.r; one=np.ones((H,W),np.float32); hz=505; vx=1090; sx=720
    a.wash(one,'rose',.5,ragged=0,edge=0,grad=np.exp(-((YY-430+noise(260,3)*35)/75)**2),blooms=2); a.wash(one,'amber',.7,ragged=0,edge=0,grad=np.exp(-((YY-hz)/62)**2)*np.exp(-((XX-sx)/520)**2)); a.wash(one,'slate',.3,ragged=0,edge=0,grad=np.clip(noise(300,5,5)-.1,0,1)*smooth(330,200,YY)*smooth(30,130,YY))
    for i in range(3): a.wash((noise(150,40+i,5)*np.array(1.)-np.abs(YY-(385+i*34))/26+.35>0).astype(np.float32),'rose',.28,ragged=14,soft=5,edge=.3)
    a.lift(blur(poly(circle(sx,hz-38,46)),1.2)); a.wash(circle(sx,hz-38,46),'amber',.55,ragged=1.5,edge=.8); q=a.pen('ochre',.8); q.line(circle(sx,hz-38,46),1.1,.3); q.flush()
    for y,am,k in ((hz-22,20,.35),(hz-6,12,.6)): R=ridge(y,am,330,int(y)); a.lift(under(R)); a.wash(under(R),'slate',k,ragged=2.5,grad=mist(R,40))
    fld=smooth(hz-2,hz+3,YY); a.lift(fld); a.wash(fld,'ochre',.3,ragged=0,edge=0,blooms=5,var=.6); u=(XX-vx)/np.maximum(YY-hz,1)    # u is constant along every furrow
    u0=-.98; pl=(u<u0)*fld; s=np.sin(u*2*np.pi/.36+noise(90,6)*.35); near=smooth(hz+35,hz+150,YY+(XX-500)*.05)
    a.wash(pl,'umber',.5,ragged=1.5,soft=1.5,blooms=3); a.wash(pl*smooth(-.1,.55,s),'umber',.95,ragged=3,soft=1.4,edge=.7,grad=near,var=.6); a.wash(pl*smooth(.6,.95,s),'sepia',.55,ragged=4,soft=1.5,grad=near); a.wash(pl*(noise(6,14,2)>.95),'sepia',.35,ragged=1.5,grad=near)
    q=a.pen(a=.55); [q.line([(vx+w*14,hz+14),(vx+w*400,hz+400)],.7,.8,dash=(r.integers(40,130),r.integers(20,60))) for w in np.arange(u0+.36,3.2,.36)]; q.flush(); q=a.pen(a=1.1); q.line([(vx+u0*12,hz+12),(vx+u0*400,hz+400)],1.6,1); q.line([(0,hz),(W,hz)],.8,1.); q.flush()
    gy=690; bx=vx+u0*(gy-hz); g=np.array
    ox,oy,L=bx+8,gy+2,200; f=lambda P:[(ox+x*L,oy+y*L) for x,y in P]
    body=spline(f([(0,-.56),(.07,-.645),(.3,-.63),(.5,-.65),(.6,-.735),(.68,-.67),(.78,-.66),(.86,-.70),(.95,-.63),(1.03,-.49),(1.0,-.445),(.93,-.46),(.86,-.50),(.80,-.40),(.73,-.31),(.6,-.27),(.3,-.25),(.12,-.29),(.02,-.40)]),8,True)
    lg=lambda x,k,w:[(f([(x,-.33)])[0],f([(x+k*.5,-.16)])[0],w*L,w*.55*L),(f([(x+k*.5,-.16)])[0],f([(x+k,0)])[0],w*.5*L,w*.42*L),(f([(x+k,0)])[0],f([(x+k+.03,0)])[0],w*.42*L,w*.36*L)]
    limbs=lg(.08,-.05,.13)+lg(.17,.05,.11)+lg(.60,.05,.11)+lg(.68,-.04,.10)+[(f([(.02,-.55)])[0],f([(-.045,-.3)])[0],5,3),(f([(-.045,-.3)])[0],f([(-.05,-.2)])[0],7,4),(f([(.85,-.67)])[0],f([(.80,-.71)])[0],9,6)]
    a.wash(circle(ox+90,oy+6,150,9),'slate',.7,ragged=5,soft=5); a.wash(circle(bx-120,oy+6,60,7),'slate',.7,ragged=5,soft=4); a.sil([body],limbs,200,'sepia',1.35); q=a.pen(a=1.4); q.line(spline(f([(.87,-.69),(.86,-.78),(.92,-.84)]),8),2.6,.1,taper=.1); q.line(spline(f([(.90,-.68),(.93,-.76),(1.0,-.79)]),8),2.4,.1,taper=.1)
    px=bx-128; q.line(f([(.62,-.60),(-.28,-.17)]),2.6,.3); q.line(f([(.56,-.70),(.66,-.70)]),4,.1); q.line(spline([(px+46,gy-78),(px+66,gy-44),(px+80,gy-14),(px+100,gy+5)],8),4,.3); q.line([(px+80,gy-14),(ox-.28*L,oy-.17*L)],3.4,.2); q.flush(); a.sil([[(px+78,gy-18),(px+108,gy+8),(px+82,gy+8)]],(),40,'sepia',1.6)
    a.person(px,gy+3,142,arms=[(px+47,gy-78)],hat=True,step=.09,bend=.10,k=1.5); a.wash(circle(px+74,gy+9,34,8),'umber',1,ragged=5); a.splat(px+60,gy+8,30,26,'umber',.9,3.5); return a
