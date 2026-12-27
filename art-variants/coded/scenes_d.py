from parts import *

def s21():  # Devlog 6: Carbon reads the genome like a book
    a=Art(21); r=a.r; a.glaze(circle(800,330,430,300),'teal',.32,ragged=70,soft=22,blooms=4,grad=smooth(10,120,YY)); a.glaze(circle(800,640,620,150),'indigo',.3,ragged=60,soft=20); a.draft([(800,330,270),(800,330,390)],[[(800,20),(800,700)],[(330,330),(1270,330)]],a=.4)
    top=lambda s:spline([(800,690),(800+s*110,632),(800+s*290,628),(800+s*520,668)],14); bot=lambda s:spline([(800,835),(800+s*110,777),(800+s*300,775),(800+s*560,820)],14)
    cv=np.array([(255,690),(1345,690),(1400,850),(800,868),(200,850)]); a.wash(cv+np.array([0,16]),'umber',.6,ragged=5,soft=12); solid_(a,cv,'rust',1.1); outline(a,[cv],2)
    for s in (-1,1):
        for k in range(4,-1,-1): pg=np.vstack([top(s)+[0,k*5],(bot(s)+[0,k*5])[::-1]]); a.lift(poly(pg)); a.wash(pg,'ochre',.16+.03*k,ragged=.4); outline(a,[pg],1.1 if k else 1.8)
        a.wash(poly(pg)*np.exp(-np.abs(XX-800)/55),'umber',.75,ragged=0,edge=0); T,B=top(s),bot(s); cs=['coral','teal','ochre','indigo']; cells={c:[] for c in cs}
        for v in np.linspace(.14,.88,7):
            for u in np.arange(.14,.93,.034):
                if int((u-.14)/.034)%7==6: continue
                p=lambda uu,vv:T[int(uu*(len(T)-1))]*(1-vv)+B[int(uu*(len(B)-1))]*vv; cells[cs[r.integers(4)]].append([p(u,v-.028),p(u+.026,v-.028),p(u+.026,v+.028),p(u,v+.028)])
        for c,ps in cells.items(): a.wash(many(ps),c,.95,ragged=.4,edge=.5)
    t=np.linspace(0,1,700); yy=715-690*t; A=26+92*smooth(0,.5,t); ph=t*2*np.pi*2.5; s1=np.c_[800+A*np.sin(ph),yy]; s2=np.c_[800-A*np.sin(ph),yy]; z=np.cos(ph)
    def rib(S,sel,c,k):
        idx=np.where(sel)[0]
        for g in np.split(idx,np.where(np.diff(idx)>1)[0]+1):
            if len(g)<4: continue
            w=(6+5*np.abs(z[g]))*(.55+.45*smooth(0,.4,t[g])); d=np.gradient(S[g],axis=0); n=np.c_[-d[:,1],d[:,0]]/np.hypot(*d.T)[:,None]; U,L=S[g]+n*w[:,None],S[g]-n*w[:,None]; solid_(a,np.vstack([U,L[::-1]]),c,k); outline(a,[U,L],1.4,closed=False)
    rib(s1,z<0,'slate',.8); rib(s2,z>=0,'slate',.8); pr=[('coral','teal'),('ochre','indigo')]
    for i in range(20,690,17):
        if abs(np.sin(ph[i]))<.25: continue
        u,v=s1[i],s2[i]; m=(u+v)/2; c=pr[r.integers(2)][::r.choice([-1,1])]
        for p0,c0 in ((u,c[0]),(v,c[1])): solid_(a,[(p0[0],p0[1]-4),(p0[0],p0[1]+4),(m[0],m[1]+4),(m[0],m[1]-4)],c0,.95,ragged=.5)
    rib(s1,z>=0,'teal',1.); rib(s2,z<0,'teal',1.); a.splat(800,200,190,40,'teal',.7,6); return a

def s22():  # Engineering colleges: which branch
    a=Art(3); r=a.r; a.wash(ONE,'amber',.5,ragged=0,edge=0,grad=np.exp(-((YY-690)/150)**2),blooms=2); a.glaze(circle(820,330,620,290),'sage',.34,ragged=80,soft=26,blooms=5,grad=smooth(10,120,YY))
    for y,c,k in ((735,'slate',.4),(770,'sage',.6)): R=ridge(y,18,280,y); a.wash(under(R),c,k,ragged=4,grad=mist(R,60))
    g=ridge(815,9,300,5); a.lift(under(g),.9); a.wash(under(g),'moss',.85,ragged=3,blooms=2); S=[]; E=[]
    def grow(p,t,L,w,d,tag):
        n=max(int(L/14),2)
        for i in range(n): q_=(p[0]+14*np.cos(t),p[1]+14*np.sin(t)); S.append((p,q_,w*(1-.3*i/n),w*(1-.3*(i+1)/n))); p=q_; t+=r.normal(0,.07)
        if d==0: E.append((p,tag)); return
        if d<=2: E.append((p,tag))
        k=r.choice([2,3]) if d<6 else 3; sp=np.linspace(-.62,.62,k)
        for i,s in enumerate(sp): grow(p,t*.88+(-np.pi/2)*.12+s+r.normal(0,.12),L*r.uniform(.68,.86),w*.62,d-1,tag if d<6 else i)
    grow((800,835),-np.pi/2,215,66,6,0)
    m=np.zeros((2*H,2*W),np.uint8); [cv2.line(m,(round(p[0]*32),round(p[1]*32)),(round(q_[0]*32),round(q_[1]*32)),255,max(1,round(w0*2)),cv2.LINE_AA,4) for p,q_,w0,w1 in S]; m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)/np.float32(255); rt=many([spline([(766,770),(742,825),(680,846)],8).tolist()+[(800,846)],spline([(834,770),(858,825),(925,846)],8).tolist()+[(800,846)]]); m=np.maximum(m,rt); a.lift(m); a.wash(m,'umber',1.15,ragged=.8,var=.7,vs=50,edge=.8); a.wash(m*smooth(-10,30,XX-800),'sepia',.45,ragged=1)
    q=a.pen(a=.9); [q.line(spline([(800+x,835),(800+x*.8+r.normal(0,4),740),(800+x*.6,650)],8),1,.8) for x in (-26,-14,-3,9,21)]; q.flush(m); LV={0:['moss','sage','ochre'],1:['coral','red','amber'],2:['teal','deep','slate']}; G={}; q=a.pen(a=.8)
    for (x,y),tag in E:
        for _ in range(7): B,v=leafp(x+r.normal(0,20),y+r.normal(0,17),r.uniform(13,25),r.uniform(0,6.28)); G.setdefault(r.choice(LV[tag],p=[.5,.3,.2]),[]).append(B); q.line(B,.55,.15,closed=True)
    for c,ps in G.items(): mm=many(ps); a.lift(mm,.75); a.wash(mm,c,.95,ragged=.7,var=.7,vs=30,edge=.7)
    q.flush(); fl=[leafp(r.uniform(420,1200),r.uniform(822,880),r.uniform(12,20),r.uniform(-.4,.4))[0] for _ in range(34)]; a.wash(many(fl),'coral',.9,ragged=.6); outline(a,fl,.5,k=.7)
    a.person(560,842,118,arms=[(604,752)],k=1.7,flip=1); q=a.pen(); q.line(g,1.3); [q.line([(x,y+2),(x+r.uniform(-4,5),y-r.uniform(6,15))],.8,.3) for x,y in zip(g[::4,0],g[::4,1])]; q.flush(1-m); return a
def leafp(x,y,s,t): f=place(x,y,s,t); return f(spline([(0,0),(.35,-.24),(1,0),(.35,.24)],5,True)),f([(0,0),(1,0)])

def s23():  # Cursor's traces: footprints left by the pointer
    a=Art(23); r=a.r; dn=noise(330,6,4); a.wash(ONE,'ochre',.55,ragged=0,edge=0,blooms=5,var=.5); a.wash(ONE,'rose',.4,ragged=0,edge=0,grad=smooth(-.2,.9,dn)); rp=np.sin((YY*.95+XX*.18+dn*70+noise(60,9,3)*7)/8.5); a.wash(smooth(.35,.95,rp),'umber',.2,ragged=0,edge=0,soft=.8)
    cur=np.array([(0,0),(0,17),(3.9,13.2),(6.6,19.4),(9.2,18.2),(6.6,12.2),(12,12.2)])-[4.5,9]; path=resample(spline([(60,800),(220,700),(330,560),(500,520),(650,600),(800,640),(940,540),(1010,420),(1130,300),(1290,230),(1420,120),(1560,60)],24),58); q=a.pen(a=1.1)
    for i,(p,n) in enumerate(zip(path[:-1],path[1:])):
        t=np.arctan2(*(n-p)[::-1]); nn=np.array([-np.sin(t),np.cos(t)])*(19 if i%2 else -19); f=place(*(p+nn),1.9,t+np.pi/2+.33); C_=f(cur); a.gouache(poly(C_+np.array([3,4])),PAPER,.7); a.wash(C_,'umber',1.15,ragged=.6,edge=.9); q.line(C_,1,.2,closed=True)
    q.flush(); k=np.argmin(np.hypot(path[:,0]-985,path[:,1]-450)); lm=lens(a,985,440,195,.82,280); a.wash(lm,'teal',.22,ragged=.5); f=place(975,440,15.5,.35); C_=f(cur); cm=poly(C_)*lm; a.wash(np.roll(cm,(9,8),(0,1)),'umber',.5,ragged=1,soft=5); a.lift(cm); a.wash(cm,'indigo',1.1,ragged=.8); B={}
    for u in np.arange(-6,9,.98):
        for v in np.arange(-10,12,.98): B.setdefault(r.choice(['teal','coral','ochre','slate','indigo','night'],p=[.2,.17,.17,.16,.15,.15]),[]).append(f([(u,v),(u+.78,v),(u+.78,v+.78),(u,v+.78)]))
    ins=cv2.erode((cm>.9).astype(np.uint8),np.ones((9,9))).astype(np.float32)
    for c,ps in B.items():
        if c!='night': mm=many(ps)*ins; a.lift(mm,.85); a.wash(mm,c,.9,ragged=.3)
    outline(a,[C_],2.6,clip=lm); a.gouache(poly(np.vstack([circle(985,440,178,a0=195,a1=250),circle(985,440,160,a0=250,a1=195)])),PAPER,.5); a.draft([(985,440,290)],[],a=.4); return a

def s24():  # Khoj: many trails, one treasure
    a=Art(24); r=a.r; h=noise(260,12,5); from skimage import measure; v=smooth(0,1,1.3-np.hypot((XX-800)/800,(YY-450)/450)**2.6+noise(110,9)*.3); a.wash(ONE,'sage',.45,ragged=0,edge=0,grad=v*smooth(-.4,.6,h),blooms=4); a.wash((h<-.45).astype(np.float32),'teal',.5,ragged=3,soft=3,grad=v); a.wash((h>.75).astype(np.float32),'coral',.45,ragged=4,soft=4,grad=v); q=a.pen(a=.55); [[q.line(c[::4,::-1],.7,.3) for c in measure.find_contours(h,l) if len(c)>60] for l in np.arange(-1.4,1.5,.17)]; q.flush(v)
    cx,cy,R=800,455,215
    for P,c in ([(150,190),(300,260),(380,180),(500,280),(610,340)],'red'),([(140,740),(270,640),(420,720),(520,600),(620,560)],'teal'),([(1460,170),(1320,250),(1230,170),(1110,270),(990,340)],'indigo'),([(1470,750),(1340,650),(1210,740),(1090,620),(980,570)],'rust'):
        q=a.pen(c,1.25); q.line(spline(P,24),3,.4,dash=(15,12)); q.flush(); x,y=P[0]; s=1 if x<800 else -1; pl=[(x,y+8),(x,y-92)]; q=a.pen(a=1.2); q.line(pl,2.6,.2); q.flush(); F=spline([(x,y-92),(x+s*30,y-98),(x+s*62,y-84)],8).tolist()+spline([(x+s*62,y-46),(x+s*30,y-58),(x,y-50)],8).tolist(); solid_(a,F,c,1.05); outline(a,[F],1.5); a.wash(circle(x,y+8,22,6),'umber',.8,ragged=1.5,soft=2); a.person(x-s*34,y+12,88,arms=[(x-2*s,y-52)],flip=s,k=1.7)
    a.wash(circle(cx+15,cy+20,R+40),'umber',.6,ragged=3,soft=13); ring=poly(circle(cx,cy,R+38,n=240)); face=poly(circle(cx,cy,R,n=240)); a.lift(ring); a.wash(ring*(1-face),'ochre',1.15,ragged=.5,edge=1.1,var=.6); a.wash(ring*(1-face)*smooth(-120,220,(XX-cx)+(YY-cy)),'umber',.75,ragged=.5); a.wash(face,'ochre',.2,ragged=.5,blooms=2); a.wash(face*smooth(R-60,R,np.hypot(XX-cx,YY-cy)),'umber',.4,ragged=0,edge=0); outline(a,[circle(cx,cy,q_,n=240) for q_ in (R+38,R+24,R)],2)
    q=a.pen(a=1.1); [q.line([(cx+np.cos(t)*(R-8),cy+np.sin(t)*(R-8)),(cx+np.cos(t)*(R-(26 if i%6==0 else 17)),cy+np.sin(t)*(R-(26 if i%6==0 else 17)))],1.6 if i%6==0 else .9,.05) for i,t in enumerate(np.linspace(0,6.2832,73)[:-1])]; q.flush(); rose_(a,cx,cy,R-42,'slate',.9)
    f=place(cx,cy,1,.62); nd=f([(0,-172),(19,0),(-19,0)]); sd=f([(0,172),(19,0),(-19,0)]); a.wash(np.vstack([nd[:2],sd[:1],nd[2:]])+np.array([7,9]),'umber',.55,ragged=1,soft=4); solid_(a,nd,'red',1.3); solid_(a,sd,'indigo',1.2); a.wash(f([(0,-172),(19,0),(0,0)]),'umber',.5,ragged=.5); a.wash(f([(0,172),(19,0),(0,0)]),'night',.5,ragged=.5); outline(a,[nd,sd],1.6); solid_(a,circle(cx,cy,15),'ochre',1.2); outline(a,[circle(cx,cy,15),circle(cx,cy,4)],1.5)
    kn=[(cx-17,cy-R-36),(cx+17,cy-R-36),(cx+13,cy-R-62),(cx-13,cy-R-62)]; solid_(a,kn,'ochre',1.2); outline(a,[kn],1.6); q=a.pen('umber',1.2); q.line(circle(cx,cy-R-92,33),6,.2); q.flush(); return a

def s25():  # Hackathon: three nights, five tents, no sleep
    a=Art(25); r=a.r; night(a,840); a.gouache(np.exp(-((YY-700)/90)**2),C['coral'],.3); stars(a,560,640); cx,cy,R=800,900,690; q=a.pen('gold',.6); q.line(circle(cx,cy,R,a0=205,a1=335,n=200),1,.2,dash=(14,9)); q.flush(light=True)
    for ang,ph in ((222,-.45),(270,0),(318,.45)):
        x,y=cx+R*np.cos(np.radians(ang)),cy+R*np.sin(np.radians(ang)); y=max(y,205); glow(a,x,y,85,hexc('#cfd6ea'),.42); o=poly(circle(x,y,52)); a.gouache(o,hexc('#f6edd6'),1); a.wash(o*(noise(30,int(ang),4)>.3),'slate',.3,ragged=2,soft=2)
        if ph: a.gouache(o*blur(poly(circle(x-ph*95,y-6,52)),1.5),C['night'],.93)
    for y,am,k in ((690,40,1.),(745,26,1.4)): RR=ridge(y,am,300,y); a.wash(under(RR),'night',k,ragged=3,grad=.5+.5*mist(RR,70))
    g=ridge(800,10,280,6); a.wash(under(g),'night',2.,ragged=2); 
    for x,s,c in ((190,.8,'teal'),(1420,.82,'coral'),(480,1.02,'ochre'),(1130,1.04,'rust'),(805,1.3,'amber')):
        y=np.interp(x,g[:,0],g[:,1])+22; f=place(x,y,120*s); T=f([(-1.05,0),(0,-1.12),(1.05,0)]); gl=np.exp(-(((XX-x)/(95*s))**2+((YY-y+42*s)/(75*s))**2)); glow(a,x,y-30,130*s,'amber',.4); m=poly(T); a.gouache(m,C[c],1); a.gouache(m*gl,hexc('#ffe2a0'),.85); a.wash(m*(1-gl).clip(0,1),'night',.75,ragged=0,edge=0); op=f([(-.24,0),(0,-.88),(.24,0)]); a.gouache(op,hexc('#fff0c4'),.95); q=a.pen('night',1.6); q.line(T,2.2,.4,closed=True); q.line(f([(0,-1.12),(0,-1.28)]),2.4,.1); [q.line(f([(0,-1.1),(u,0)]),1,.4) for u in (-.62,.62)]; q.line(op,1.4,.3); q.flush(); q=a.pen('gold',.6); [q.line(f([(u*.55,-.5),(u*1.45,.07)]),.9,.1) for u in (-1,1)]; q.flush(light=True)
        if s>1: a.sil([f(circle(-.04,-.40,.066,.075)),f(spline([(-.13,-.30),(.05,-.30),(.12,0),(-.17,0)],6,True)),f([(.06,-.13),(.21,-.13),(.21,0),(.06,0)])],(),60,'night',2.4,0)
        a.gouache(np.exp(-(((XX-x)/(150*s))**2+((YY-y-16)/(15*s))**2)),C['amber'],.45)
    return a

def s26():  # RL questions: a cabinet of thirty-five drawers
    a=Art(26); r=a.r; a.glaze(circle(800,450,720,360),'ochre',.35,ragged=70,soft=22,blooms=4,grad=smooth(10,120,np.minimum(YY,H-YY))); X0,Y0,cw,ch=296,84,144,144; cab=rrect(X0-34,Y0-34,X0+7*cw+34,Y0+5*ch+28,8); a.wash(cab+np.array([14,18]),'umber',.6,ragged=4,soft=12); solid_(a,cab,'umber',1.1,vs=140); outline(a,[cab,rrect(X0-22,Y0-22,X0+7*cw+22,Y0+5*ch+16,4)],1.8); feet=[[(x,Y0+5*ch+28),(x+60,Y0+5*ch+28),(x+48,Y0+5*ch+54),(x+12,Y0+5*ch+54)] for x in (X0-24,X0+7*cw-36)]; solid_(a,many(feet),'umber',1.3); outline(a,feet,1.6)
    op={(1,1):'star',(4,0):'leaf',(5,2):'orb',(2,3):'gear',(0,4):'bird',(6,3):'dice',(3,2):'loop'}
    def front(x,y,w,h,c,k,q):
        b=rrect(x,y,x+w,y+h,5); m=poly(b); a.lift(m); a.wash(m,c,k,ragged=.6,var=.75,vs=46,edge=.9); q.line(b,1.6,.3,closed=True); q.line(rrect(x+8,y+8,x+w-8,y+h-8,3),.7,.3,closed=True); lb=[(x+w/2-26,y+h*.24),(x+w/2+26,y+h*.24),(x+w/2+26,y+h*.24+20),(x+w/2-26,y+h*.24+20)]; a.gouache(poly(lb),PAPER,.95); q.line(lb,1.1,.2,closed=True); q.line([(lb[0][0]+8,lb[0][1]+10),(lb[1][0]-8+r.uniform(-12,0),lb[0][1]+10)],1.2,.6); K=circle(x+w/2,y+h*.68,9); a.wash(K+np.array([3,5]),'night',.7,ragged=.5,soft=2); a.lift(poly(K)); a.wash(K,'ochre',1.2,ragged=.4); q.line(K,1.4,.1,closed=True)
    q=a.pen(a=1.1)
    for j in range(5):
        for i in range(7):
            if (i,j) not in op: front(X0+i*cw+5,Y0+j*ch+5,cw-10,ch-10,r.choice(['rust','umber','ochre'],p=[.45,.25,.3]),r.uniform(.6,.95),q)
    q.flush()
    for (i,j),kd in op.items():
        x,y=X0+i*cw+5,Y0+j*ch+5; w=cw-10; hole=[(x,y),(x+w,y),(x+w,y+ch-10),(x,y+ch-10)]; a.lift(poly(hole)); a.wash(hole,'night',1.7,ragged=.5); glow(a,x+w/2,y+46,46,'amber',.95); q=a.pen(a=1.15); cx,cy=x+w/2,y+26
        if kd=='star': o=[(cx+30*(1 if z%2==0 else .45)*np.sin(z*np.pi/5),cy-30*(1 if z%2==0 else .45)*np.cos(z*np.pi/5)) for z in range(10)]; solid_(a,o,'amber',.8); q.line(o,1.5,.2,closed=True)
        if kd=='leaf':
            for t in (-2.2,-1.57,-.95): B,v=leafp(cx,cy+30,62,t); solid_(a,B,'moss',1); q.line(B,1.2,.2,closed=True); q.line(v,.8,.1)
        if kd=='orb': o=circle(cx,cy,29); solid_(a,o,'teal',1.1); q.line(o,1.5,.2); q.line(circle(cx,cy,46,12,-18),1.6,.1)
        if kd=='gear': o=gear(cx,cy,33,10); solid_(a,o,'slate',1.2); q.line(o,1.4,.1,closed=True); a.gouache(circle(cx,cy,11),C['amber'],1); q.line(circle(cx,cy,11),1.3,.1)
        if kd=='bird': f=place(cx,cy-6,1); o=[f([(-46,-14),(-4,4),(8,-38),(16,2),(50,-8),(12,22),(-6,22)])]; solid_(a,o[0],'ochre',.15); q.line(o[0],1.5,.2,closed=True); q.line(f([(-4,4),(12,22),(16,2)]),1,.1)
        if kd=='dice': o=place(cx,cy,1,.3)(rrect(-25,-25,25,25,6)); solid_(a,o,'red',1.05); q.line(o,1.5,.1,closed=True); a.gouache(many([circle(*place(cx,cy,1,.3)([p])[0],4.6) for p in ((-13,-13),(13,13),(0,0),(-13,13),(13,-13))]),PAPER,1)
        if kd=='loop': q.line(spline([(cx+36*np.sin(t),cy+20*np.sin(2*t)) for t in np.linspace(0,6.283,28)],4),4.5,.1)
        q.flush(); q=a.pen(a=1.15); fy=y+52; sd=many([[(x,fy),(x+w,fy),(x+w+9,fy+15),(x-9,fy+15)]]); a.lift(sd); a.wash(sd,'umber',1.2,ragged=.4); front(x-9,fy+12,w+18,ch-14,'rust',.75,q); a.wash([(x-9,fy+ch-2),(x+w+9,fy+ch-2),(x+w+4,fy+ch+12),(x-4,fy+ch+12)],'night',.7,ragged=2,soft=4); q.flush()
    return a

def s27():  # Parameter golf: so close, and a little too heavy
    a=Art(27); r=a.r; cloudsky(a,'slate','rose',430,.55); x=np.arange(0,W+8,4.); y=300+395*(1-np.exp(-x/330))-250*smooth(1090,1700,x)+14*np.sin(x/95)*np.exp(-x/900); hx=1010; hy=np.interp(hx,x,y)
    for yy_,c,k in ((400,'slate',.4),(470,'sage',.55)): R=ridge(yy_,44,300,yy_); a.wash(under(R),c,k,ragged=4,grad=mist(R,110),blooms=1)
    T=np.c_[x,y]; tm=poly(under(T)); a.lift(tm); a.wash(tm,'moss',.62,ragged=2,blooms=4,var=.5); 
    for i in range(1,9): L=T+np.c_[0*x,i*26+i*i*2.2+0*x]; a.wash(under(L),('sage','moss')[i%2],.16,ragged=2,edge=1.2); q=a.pen(a=.55); q.line(L[::3],.8,.5); q.flush()
    gr=np.vstack([T[(x>860)&(x<1190)],[(1150,hy+48),(1010,hy+62),(890,hy+40)]]); a.wash(spline(gr[::9],6,True),'sage',.5,ragged=1); 
    for bx,by,w,h in ((560,735,120,34),(1330,700,110,34),(300,690,70,22)): o=circle(bx,by,w,h,8,n=60); a.lift(poly(o)); a.wash(o,'ochre',.6,ragged=6,edge=1); q=a.pen(a=.8); q.line(spline(o[::6],8,True),1.1,.8); [q.dot(bx+r.normal(0,w*.4),by+r.normal(0,h*.35),1) for _ in range(40)]; q.flush()
    q=a.pen(a=1.25); q.line(T,2,.5); q.line([(hx,hy+4),(hx,hy-215)],3,.1); q.flush(); a.wash(circle(hx,hy+5,25,7),'night',2.4,ragged=.4); fl=spline([(hx,hy-215),(hx+50,hy-204),(hx+118,hy-176)],8).tolist()+spline([(hx+118,hy-176),(hx+55,hy-160),(hx,hy-142)],8).tolist(); solid_(a,fl,'red',1.15); outline(a,[fl],1.6)
    px,ph,P=70,np.interp(70,x,y),[]; hops=[(330,190),(560,140),(760,92),(915,58),(1075,46)]; q=a.pen('sepia',1.)
    for nx,hh in hops: ny=np.interp(nx,x,y)-15; u=np.linspace(0,1,40); q.line(np.c_[px+(nx-px)*u,ph+(ny-ph)*u-4*hh*u*(1-u)],1.7,.15,dash=(10,10)); px,ph=nx,ny
    q.flush(); bx,by=1118,np.interp(1118,x,y)-27; a.wash(circle(bx+8,by+27,30,7),'night',.9,ragged=1.5,soft=2); b=circle(bx,by,29); a.lift(poly(b)); a.wash(b,'ochre',.12,ragged=.4); a.wash(poly(b)*smooth(-10,32,(XX-bx)*.6+(YY-by)),'slate',.8,ragged=.4); outline(a,[b],1.9); q=a.pen(a=.7); [q.line(circle(bx+u*8,by+v*8,2.6,a0=20,a1=200,n=10),.9,0) for u in range(-3,4) for v in range(-3,4) if u*u+v*v<9]; q.flush()
    q=a.pen('red',1.); q.line([(hx+4,hy-52),(bx,hy-52)],1.5,.1); q.line([(hx+4,hy-60),(hx+4,hy-44)],1.5,.1); q.line([(bx,hy-60),(bx,hy-44)],1.5,.1); q.flush(); a.person(64,np.interp(64,x,y)+4,128,arms=[(112,np.interp(64,x,y)-58)],hat=True,k=1.7); q=a.pen(a=1.3); q.line([(112,np.interp(64,x,y)-60),(142,np.interp(140,x,y)-6),(154,np.interp(150,x,y)-8)],2.6,.1); q.flush(); return a

def s28():  # Programming is doomed: a field of old keys, one of them sprouting
    a=Art(28); r=a.r; hz=430; a.wash(ONE,'coral',.75,ragged=0,edge=0,grad=np.exp(-((YY-hz+20)/130)**2),blooms=3); a.wash(ONE,'amber',.8,ragged=0,edge=0,grad=np.exp(-((YY-hz)/70)**2)); a.wash(ONE,'violet',.7,ragged=0,edge=0,grad=smooth(330,0,YY)*(1+.5*noise(230,6,5)),blooms=3); s=circle(1200,hz-98,74); a.gouache(blur(poly(s),1),hexc('#fbe3b0'),1); outline(a,[s],1.1,'ochre')
    for y,am,k,c in ((hz-6,24,.6,'slate'),(hz+30,16,.7,'violet')): R=ridge(y,am,280,y); a.wash(under(R),c,k,ragged=3,grad=mist(R,70))
    fld=ridge(hz+70,8,300,4); a.lift(under(fld),.85); a.wash(under(fld),'moss',.8,ragged=3,blooms=4); a.wash(under(ridge(700,14,300,5)),'deep',.4,ragged=14,soft=14)
    caps=[(190,565,62,-.16,'slate'),(480,540,54,.10,'ochre'),(850,548,50,-.07,'rose'),(1080,552,56,.2,'slate'),(1390,560,64,-.12,'ochre'),(330,720,92,.13,'rose'),(1200,715,96,-.17,'slate'),(720,770,118,-.05,'ochre'),(1490,790,100,.12,'rose')]
    for n,(x,y,s,t,c) in enumerate(sorted(caps,key=lambda q_:q_[1])):
        f=place(x,y,s,t); O=f(rrect(-1,-1.12,1,1.0,.2)); I=f(rrect(-.70,-.98,.70,.42,.18)); gm=smooth(y+s*.58,y+s*.38,YY+noise(24,n+3,3)*s*.10); a.wash(poly(O+np.array([s*.24,s*.12]))*gm,'night',.8,ragged=2,soft=5); m=poly(O)*gm; a.lift(m); a.wash(m,c,.85,ragged=1,var=.65,blooms=1); a.wash(m*(1-poly(I)),'umber',.6,ragged=.8); a.wash(m*smooth(.1,1.1,((XX-x)/s)),'night',.4,ragged=1); a.gouache(poly(I)*m*smooth(.6,-1,((YY-y)/s)),PAPER,.35); q=a.pen(a=1.25); q.line(O,2,.5,closed=True); q.line(I,1.5,.5,closed=True); [q.line(f([(u*1,v),(u*.70,w)]),1,.3) for u,v,w in ((-.94,-1.06,-.93),(.94,-1.06,-.93))]; cr=[(-.5+r.normal(0,.1),-1.1)]; 
        for _ in range(5): cr.append((cr[-1][0]+r.uniform(.02,.26),cr[-1][1]+r.uniform(.12,.3)))
        q.line(f(cr),1.4,.6)
        if n%3==0: q.line(f([(-.3,-.62),(-.02,-.36),(-.3,-.1)]),4,.4); q.line(f([(.06,-.1),(.36,-.1)]),4,.4)
        elif n%3==1: [q.line(circle(*f([(u,-.3)])[0],s*.05,n=12),4,.1) for u in (-.3,0,.3)]
        else: q.line(f([(-.12,-.66),(-.3,-.66),(-.3,-.3),(-.42,-.28),(-.3,-.26),(-.3,.08),(-.12,.08)]),3.2,.3); q.line(f([(.12,-.66),(.3,-.66),(.3,-.3),(.42,-.28),(.3,-.26),(.3,.08),(.12,.08)]),3.2,.3)
        q.flush(gm); [blades(a,x+u*s,y+s*.62,6,s*r.uniform(.3,.62),s*.2,r.choice(['moss','deep']),max(3.5,s*.055)) for u in (-1.05,-.6,-.1,.42,.95)]
        if s==118:
            q=a.pen('moss',1.3); st=spline([(x+10,y-s*1.08),(x+2,y-s*1.5),(x+24,y-s*1.95)],14); q.line(st,5,.3); q.flush(opaque=.9)
            for p,z,t_ in ((st[10],62,-2.6),(st[14],70,-.5),(st[20],44,-2.3)): B,v=leafp(*p,z,t_); solid_(a,B,'sage',1.1); outline(a,[B,v],1.4)
            e=st[-1]
            for j in range(6): B,v=leafp(*e,34,j*np.pi/3+.2); solid_(a,B,'coral',.9); outline(a,[B],1.2)
            solid_(a,circle(*e,9),'ochre',1.2); outline(a,[circle(*e,9)],1.2)
    q=a.pen(a=1); [q.line(spline([(x-w,y-w*.4),(x-w*.4,y-w*.5),(x,y),(x+w*.4,y-w*.5),(x+w,y-w*.4)],8),1.5,.2) for x,y,w in ((420,180,24),(500,220,16),(370,250,13),(900,130,15))]; q.flush(); return a

def s29():  # SAM: a grey world where only what you asked for has colour
    a=Art(29); r=a.r; a.wash(ONE,'grey',.35,ragged=0,edge=0,blooms=5,var=.7); a.wash(smooth(.1,.5,noise(150,6,5)),'slate',.3,ragged=4,edge=0); trees=[(r.uniform(0,W),r.uniform(0,H),r.uniform(13,25)) for _ in range(330)]
    Rd=[(spline([(-60,250),(300,300),(700,430),(1100,520),(1680,560)],30),118),(spline([(1010,-60),(960,180),(840,430),(700,660),(640,960)],30),104),(spline([(-60,560),(170,520),(330,560),(420,690),(400,960)],30),62),(spline([(960,190),(1080,330),(1260,440),(1430,470),(1680,480)],30),56),(spline([(1680,760),(1300,700),(1080,740),(900,860),(850,960)],30),62)]
    lines=[]
    def band(P,w): P=resample(P,8); d=np.gradient(P,axis=0); n=np.c_[-d[:,1],d[:,0]]/np.hypot(*d.T)[:,None]; return P,n,np.vstack([P+n*w/2,(P-n*w/2)[::-1]])
    allr=many([band(P,w+20)[2] for P,w in Rd]); tr=[(x,y,s) for x,y,s in trees if allr[max(0,int(y-s)):int(y+s)+1,max(0,int(x-s)):int(x+s)+1].max(initial=0)<.1]; cm=many([circle(x,y,s) for x,y,s in tr]); a.wash(cm,'slate',.55,ragged=2.5,var=.7,vs=30,edge=.8); q=a.pen('slate',1); [q.line(circle(x,y,s*r.uniform(.8,1),n=20),1,1.2) for x,y,s in tr]; q.flush()
    for k in (2,3,4,1,0):
        P,w=Rd[k]; P,n,B=band(P,w); a.wash(poly(B+np.array([5,9])),'night',.5,ragged=1,soft=7); m=poly(B); a.lift(m); a.wash(m,'slate',.42,ragged=.6,var=.5); q=a.pen(a=1.); q.line(P+n*w/2,1.6,.2); q.line(P-n*w/2,1.6,.2); q.flush(); q=Pen(a,PAPER,.9); lanes=4 if w>90 else 2; [q.line(P+n*w*(j/lanes-.5),1.6,.1,dash=(18,16) if j!=lanes/2 or lanes==2 else None) for j in range(1,lanes)]; q.flush(light=True); lines.append((k,P,n,w,lanes))
    pal=['red','amber','teal','coral','indigo','moss','violet','ochre','rust','deep']; ci=0; cover={0:None,1:poly(band(*Rd[0])[2])}; boxes=[]
    for k,P,n,w,lanes in lines:
        for j in range(lanes):
            pos=int(r.uniform(4,20))
            while pos<len(P)-6:
                c=P[pos]+n[pos]*w*((j+.5)/lanes-.5); d=P[min(pos+1,len(P)-1)]-P[pos]; t=np.arctan2(d[1],d[0]); L=r.choice([1,1,1,1.7]); x,y=c; pos+=int(r.uniform(13,34)*(1 if w>90 else 1.3))
                if not(25<x<W-25 and 25<y<H-25) or (k==1 and cover[1][int(y),int(x)]>0) or (k in(2,4) and allr is None): continue
                if k==3 and poly(band(*Rd[0])[2])[int(y),int(x)]>0 or k==3 and x<990: continue
                f=place(x,y,1,t); b=f(rrect(-17*L,-8.5,17*L,8.5,5)); col_=pal[ci%10]; ci+=1; a.gouache(np.clip(blur(poly(b),6)*1.6,0,1),C[col_],.5); solid_(a,b,col_,1.25,ragged=.4); q=a.pen('night',1.2); q.line(b,1.6,.1,closed=True); q.line(f([(5*L,-6),(5*L,6)]),1.3,0); q.line(f([(-9*L,-6),(-9*L,6)]),1.1,0); q.flush()
                if ci%7==3: boxes.append((b,col_))
    for b,c in boxes:
        x0,y0=b.min(0)-13; x1,y1=b.max(0)+13; q=a.pen(c,1.2); [q.line([(x+sx*13,y),(x,y),(x,y+sy*13)],2.2,.1) for x,y,sx,sy in ((x0,y0,1,1),(x1,y0,-1,1),(x1,y1,-1,-1),(x0,y1,1,-1))]; q.flush()
    return a

def s30():  # Web3Compass: agents that must earn their own storage
    a=Art(30); r=a.r; a.glaze(circle(620,450,600,380),'amber',.4,ragged=70,soft=22,blooms=5,grad=smooth(10,120,np.minimum(YY,H-YY))); a.glaze(circle(1300,430,240,280),'teal',.25,ragged=60,soft=22); S=62; hexa=lambda x,y,s:[(x+s*np.cos(t),y+s*np.sin(t)) for t in np.radians(np.arange(30,390,60))]; cells=[]
    for j in range(-6,7):
        for i in range(-8,9):
            x=560+(i+.5*(j%2))*S*np.sqrt(3); y=450+j*S*1.5; d=np.hypot((x-540)/520,(y-450)/390)+r.normal(0,.05)
            if d<.95 and 60<x and 55<y<845: cells.append((x,y,d))
    bg=many([hexa(x,y,S+5) for x,y,_ in cells]); a.wash(np.roll(bg,(14,10),(0,1)),'umber',.5,ragged=2,soft=10); a.lift(bg); a.wash(bg,'ochre',.95,ragged=1,var=.5); a.wash(bg,'umber',.25,ragged=1); q=a.pen(a=1.2); kinds=['honey']*9+['empty']*5+['cube','disk','gem','seed']; n=0; items=[]
    for x,y,d in cells:
        k=kinds[r.integers(len(kinds))]; h=hexa(x,y,S-7); m=poly(h); a.lift(m)
        if k=='honey': a.wash(m,'amber',r.uniform(.9,1.5),ragged=.8,var=.8,vs=40,edge=1); a.gouache(circle(x-18,y-22,13,6,-32),hexc('#fff3d0'),.6)
        elif k=='empty': a.wash(m,'umber',.95,ragged=.5,var=.4); a.wash(m*smooth(-10,40,(YY-y)*-1+(XX-x)*.2),'night',.6,ragged=1,edge=0)
        else: a.wash(m,'teal',.3,ragged=.5); items.append((k,x,y))
        q.line(h,1.6,.3,closed=True)
    for k,x,y in items:
        if k=='cube': A_,B_,C_=[(x,y-28),(x+25,y-14),(x,y),(x-25,y-14)],[(x-25,y-14),(x,y),(x,y+28),(x-25,y+14)],[(x+25,y-14),(x,y),(x,y+28),(x+25,y+14)]; solid_(a,A_,'coral',.5); solid_(a,B_,'coral',.95); solid_(a,C_,'rust',1.1); [q.line(z,1.4,.1,closed=True) for z in (A_,B_,C_)]
        if k=='disk':
            for v in (16,2,-12): e=np.vstack([circle(x,y+v,25,9,a0=0,a1=180),circle(x,y+v-10,25,9,a0=180,a1=360)]); solid_(a,e,'indigo',.9); q.line(e,1.3,.1,closed=True); q.line(circle(x,y+v-10,25,9),1.1,.1)
        if k=='gem': g=[(x-26,y-8),(x-14,y-24),(x+14,y-24),(x+26,y-8),(x,y+27)]; solid_(a,g,'teal',1.1); q.line(g,1.5,.1,closed=True); q.line([(x-26,y-8),(x+26,y-8)],1,.1); q.line([(x-14,y-24),(x-8,y-8),(x,y+27),(x+8,y-8),(x+14,y-24)],1,.1)
        if k=='seed': B,v=leafp(x-24,y+16,56,-.6); solid_(a,B,'moss',1.1); q.line(B,1.4,.1,closed=True); q.line(v,1,.1)
    q.flush(); bees=[(1210,215,46,2.9),(1370,330,54,2.6),(1255,500,50,3.3),(1450,560,42,3.0),(1330,700,48,3.6),(1120,690,38,3.4),(1500,190,36,2.8),(330,300,34,.4),(690,560,36,1.2)]; tq=a.pen(a=.75)
    for i,(x,y,s,t) in enumerate(bees[:7]): dx,dy=-np.cos(t),-np.sin(t); u=np.linspace(0,1,60); L=s*3.4; tq.line(np.c_[x+dx*(s*.8+L*u)+np.sin(u*9)*18*u,y+dy*(s*.8+L*u)+np.cos(u*9)*20*u-20*u],1.3,.2,dash=(6,8))
    tq.flush()
    for i,(x,y,s,t) in enumerate(bees):
        fl=1 if np.cos(t)>0 else -1; t2=t if fl>0 else t-np.pi; f=place(x,y,s,t2,fl); wg=[f(spline(P,8,True)) for P in ([(-.05,-.2),(-.5,-.95),(-.15,-1.25),(.2,-.75)],[(.1,-.2),(.05,-1.0),(.5,-1.15),(.5,-.5)])]; bd=f(circle(-.18,0,.62,.36)); hd=f(circle(.52,-.02,.25,.25)); a.wash(bd+np.array([6,10]),'umber',.35,ragged=1,soft=5); m=solid_(a,bd,'amber',1.3); st=many([f([(u,-.5),(u+.15,-.5),(u+.12,.5),(u-.03,.5)]) for u in (-.62,-.32,-.02)])*m; a.wash(st,'night',2,ragged=.4); solid_(a,hd,'night',1.6)
        for w_ in wg: a.gouache(poly(w_),PAPER,.75); a.wash(w_,'teal',.25,ragged=.4,edge=.9)
        q=a.pen(a=1.25); [q.line(z,1.5,.15,closed=True) for z in (bd,hd)]; [q.line(z,1.2,.2,closed=True) for z in wg]; [q.line(spline(f(P),8),1.3,.1) for P in ([(.62,-.22),(.8,-.5),(.98,-.5)],[(.55,-.25),(.66,-.58),(.84,-.64)])]
        if i in (1,2,4,6): bx=f([(-.32,.52),(.18,.52),(.18,1.0),(-.32,1.0)]); [q.line([f([p])[0],b_],1,.1) for p,b_ in (((-.2,.3),bx[0]),((.08,.3),bx[1]))]; solid_(a,bx,('coral','teal','ochre','rust')[i%4],1); q.line(bx,1.4,.1,closed=True); q.line([bx[0],bx[2]],.9,.1); q.line([bx[1],bx[3]],.9,.1)
        q.flush()
    return a
