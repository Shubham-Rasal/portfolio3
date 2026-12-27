from engine import *
from skimage import measure

def s01():  # Hairy problem: tangle -> funnel -> order
    a = Art(1); r = a.r
    for x, y, R, c, k in [(230,250,190,'indigo',.55),(430,190,170,'rust',.6),(330,430,200,'ochre',.6),(590,360,170,'slate',.6),(170,470,130,'rust',.5),(620,190,110,'ochre',.55),(500,520,120,'teal',.5),(760,370,90,'rust',.35)]:
        a.glaze([circle(x,y,R*r.uniform(.8,1.1),R*r.uniform(.65,.95),r.uniform(0,90))][0], c, k, ragged=44, blooms=1, var=.6)
    for c in ('rust','indigo','ochre'): a.splat(400,330,260,46,c,.8,10)
    a.draft([(1240,372,250),(1240,372,120)], [[(1240,60),(1240,700)],[(860,372),(1580,372)],[(1000,250),(1580,250)],[(1000,494),(1580,494)]])
    hill = ridge(790,26,260,5); far = ridge(705,34,300,9); far2 = ridge(650,40,380,12)
    a.wash(under(far2),'slate',.35,grad=mist(far2,60)); a.wash(under(far),'slate',.6,grad=mist(far,60)); a.wash(under(hill),'umber',.6,grad=mist(hill,85)+.12,blooms=2,ragged=4)
    fx, fy = 930, 372
    for pas in range(4):
        for c, n in (('rust',5),('indigo',4),('ochre',4),('teal',3),('sepia',1)):
            p = a.pen(c, 1.1)
            for _ in range(n):
                P = []; ph = r.uniform(0,6.28); cx, cy = r.uniform(230,560), r.uniform(230,480); R = r.uniform(90,210); d = r.choice([-1,1])
                for i in range(r.integers(9,17)):
                    ph += d*r.uniform(.6,1.0); cx += r.normal(9,26); cy += r.normal(0,24); R = np.clip(R+r.normal(0,28),50,225)
                    P.append((55+655*smooth(-60,820,cx+np.cos(ph)*R), 70+540*smooth(-40,720,cy+np.sin(ph)*R*.85)))
                v = r.uniform(-1,1); P += [(765, fy+v*120+r.normal(0,10)),(850, fy+v*98),(fx-4, fy+v*88),(fx+60, fy+v*50)]
                p.line(spline(P,22), r.choice([1.,1.4,2.]), wob=.4)
            p.flush(opaque=.8)
    F = [(fx,fy-112),(fx+128,fy-20),(fx+190,fy-15),(fx+190,fy+15),(fx+128,fy+20),(fx,fy+112)]
    a.lift(poly(F, circle(fx,fy,24,112)), 1); a.wash(poly(F),'ochre',.95,ragged=1.5,var=.5,vs=60,edge=.9)
    a.wash([(fx,fy+20),(fx+128,fy+4),(fx+190,fy+3),(fx+190,fy+15),(fx+128,fy+20),(fx,fy+112)],'umber',.6,ragged=2,soft=5)
    a.wash(circle(fx,fy,24,112),'umber',.95,ragged=1)
    p = a.pen('sepia',1.2); p.line(F,1.8,.5); p.line(circle(fx,fy,24,112),1.8,.4); p.line(circle(fx,fy,30,120,a0=95,a1=265),1.1,.4)
    p.line([(fx+128,fy-20),(fx+134,fy),(fx+128,fy+20)],1.2)
    for i in range(16): t=i/16; p.line([(fx+18+100*t,fy+(108-88*t)),(fx+18+100*t,fy+(108-88*t)*.45)],.7,.4)
    p.line([(fx+52,fy+76),(fx+58,650)],3,.3); p.flush()
    for i, c in enumerate(('indigo','rust','ochre','teal','sepia')):
        q = a.pen(c,1.3); e = (i-2)*5; o = (i-2)*30
        q.line(np.vstack([[(fx+190,fy+e)],np.c_[np.linspace(fx+192,1700,90),fy+e+(o-e)*smooth(fx+192,fx+420,np.linspace(fx+192,1700,90))]]),1.7,.25); q.flush()
    gy = np.interp(fx+30,hill[:,0],hill[:,1])
    p = a.pen(); p.line(hill,1.3); p.line(far,.7); [p.line([(x,y),(x-d*.55,y+d)],.8,.3) for x in np.sort(r.uniform(0,1590,130)) for d in [r.uniform(8,34)] for y in [np.interp(x,hill[:,0],hill[:,1])+r.uniform(3,14)]]; p.flush()
    a.person(fx+30,gy+6,170,arms=[(fx+56,650),(fx+57,628)]); return a

def s02():  # Region beta: flat road in the drizzle vs steep stair into light
    a = Art(2); r = a.r; sx, sy = 1270, 175
    glow = np.exp(-np.hypot(XX-sx,YY-sy)/330)
    a.wash(np.ones((H,W),np.float32),'amber',1.25,ragged=0,edge=0,grad=glow*smooth(30,120,np.hypot(XX-sx,YY-sy)),var=.5)
    left = smooth(1000,250,XX+noise(200,4)*160)*smooth(620,260,YY)
    for i in range(3): a.wash((noise(230,20+i,5)-YY/900*.9+.45>0).astype(np.float32),'slate',.55,ragged=30,soft=16+8*i,grad=left,edge=0,blooms=2)
    a.wash((noise(170,31,5)-.15>0).astype(np.float32),'indigo',.35,ragged=20,soft=22,grad=left,edge=0)
    for y,am,sc,k,c in [(500,60,420,.35,'slate'),(545,46,330,.5,'slate'),(585,30,260,.65,'indigo')]:
        R = ridge(y,am,sc,int(y)); a.wash(under(R),c,k,grad=mist(R,55)*smooth(1150,700,XX)); q=a.pen(a=.6); q.line(R[R[:,0]<900],.7); q.flush()
    g = ridge(640,8,300,3); a.wash(under(g),'sage',.75,grad=.35+.65*smooth(640,900,YY),blooms=3); a.wash(under(ridge(760,18,260,6)),'umber',.4,soft=12)
    # crag
    M = np.array([(880,668),(935,640),(965,560),(1010,545),(1040,455),(1085,430),(1105,340),(1150,318),(1172,235),(1215,212),(1262,250),(1290,330),(1330,362),(1352,455),(1402,498),(1425,585),(1480,622),(1560,690),(1600,720),(1600,H),(780,H)],float)
    M2 = resample(M,14); M2 = M2+np.c_[r.normal(0,4,len(M2)),r.normal(0,4,len(M2))]; mm = poly(M2)
    foot = smooth(895,690,YY+noise(90,3)*22)*smooth(815,985,XX+noise(70,13)*20+(700-YY).clip(0,None)*1.5); mf = mm*foot; a.lift(mf,.92); a.wash(mm,'ochre',.42,blooms=2,ragged=3,grad=foot)
    rk = -np.abs(noise(150,8,6))-np.abs(noise(46,9,4))*.35; gx = np.gradient(blur(rk,1.6),axis=1); gy = np.gradient(blur(rk,1.6),axis=0)
    side = smooth(-60,150,XX-(1225+(YY-230)*.10)+noise(80,5)*45); sh = np.clip((gx*.8+gy*.5)*26+side*.55-.05,0,1.25)
    a.wash(sh*mm,'umber',.8,ragged=1.5,soft=1.4,edge=.4,grad=foot); a.wash(np.clip(sh-.45,0,1)*mm,'indigo',.8,ragged=2,soft=2,edge=.3,grad=foot)
    # stair up the ridge
    C0 = spline([(890,815),(955,695),(1035,610),(1065,520),(1125,440),(1150,360),(1195,290),(1213,222)],30); q = a.pen(a=1.1); L=[];R_=[]
    S = resample(C0,13)
    for i,(x,y) in enumerate(S):
        w = 34*(1-i/len(S))**1.1+4; L.append((x-w,y)); R_.append((x+w,y+w*.12))
    st = poly(np.vstack([L,R_[::-1]])); a.lift(st,.95); a.wash(st,'amber',.45,ragged=2)
    for l,rr,(x,y) in zip(L,R_,S): q.line([l,rr],1.3,.4)
    q.line(L,1.4); q.line(R_,1.4); q.line(M2[:-14],1.7)
    q.flush()
    # flat road
    road = np.array([(520,H),(430,760),(345,690),(300,645),(312,645),(400,682),(560,735),(700,775),(785,797),(868,806),(925,816),(845,848),(815,H+30)]); rd = poly(spline(road,8)[:])
    a.lift(rd,.9); a.wash(rd,'slate',.45,ragged=3); 
    q=a.pen(); q.line(spline(road[:4],12),1.4); q.line(spline(road[4:],12),1.4); [q.line([(x,y),(x+r.uniform(8,30),y)],.6) for x,y in zip(r.uniform(0,900,220),r.uniform(690,890,220)) if rd[int(y),int(x)]<.1]; q.flush()
    a.person(500,765,118,arms=[(512,680)],k=1.8); u = np.vstack([circle(512,660,54,40,a0=180,a1=360)]+[circle(512+27*q,660,13.5,7,a0=0,a1=-180) for q in (1.5,.5,-.5,-1.5)])
    a.lift(poly(u)); a.wash(u,'red',1.0,ragged=.6,vs=30); q=a.pen(); q.line(u,1.2,.2,closed=True); [q.line(spline([(512,620),(512+16*z,634),(512+27*z,660)],8),.8,.1) for z in (-1,0,1)]; q.line([(512,612),(512,690)],1.4,.1); q.flush()
    q=a.pen('indigo',.5); [q.line([(x,y),(x-7,y+r.uniform(20,44))],.6,.1) for x,y in zip(r.uniform(0,820,420),r.uniform(40,640,420)) if r.random()<1-x/950]; q.flush()
    a.draft([(sx,sy,118),(sx,sy,215)],[[(sx,20),(sx,420)],[(960,sy),(1580,sy)]],a=.45); q=a.pen('ochre',1); q.line(circle(sx,sy,38),1.3); q.flush(); return a

def s03():  # Objective function: stuck in a shallow minimum, the deep one further on
    a = Art(3); r = a.r; h = noise(330,41,5)*.75
    B = lambda x,y,s,d: d*np.exp(-((XX-x)**2+(YY-y)**2*1.35)/(2*s*s))
    h = h-B(1090,440,170,2.6)-B(430,560,85,.85)-B(300,250,65,.8)-B(800,190,60,.7)-B(720,730,70,.8)-B(1400,720,70,.7)+B(700,450,100,.7)+B(1330,200,110,.9)+B(180,740,110,.8); h = blur(h,5)
    vig = smooth(0,1,1.25-np.hypot((XX-800)/800,(YY-450)/450)**2.4+noise(120,9)*.35)
    one = np.ones((H,W),np.float32); z = (h-h.min())/(h.max()-h.min())
    a.wash(one,'sage',.55,ragged=0,edge=0,grad=vig*smooth(.42,.6,z)*smooth(.85,.66,z),blooms=4)
    a.wash((z>.72).astype(np.float32),'coral',.75,ragged=10,soft=7,grad=vig,blooms=2); a.wash((z>.84).astype(np.float32),'rust',.5,ragged=8,soft=5,grad=vig)
    gy,gx = np.gradient(blur(h,3)); sh = np.clip((-gx*.7-gy*.7)*55,0,1); a.wash(sh,'slate',.75,ragged=0,edge=0,grad=vig,soft=2)
    for lv,c,k in [(.44,'teal',.4),(.36,'teal',.5),(.27,'teal',.6),(.18,'deep',.7),(.09,'deep',.6)]: a.wash((z<lv).astype(np.float32),c,k,ragged=3,soft=2,edge=1,grad=vig)
    p,q = a.pen(a=.75),a.pen(a=1.1)
    for i,lv in enumerate(np.linspace(.03,.97,40)):
        for c in measure.find_contours(z,lv):
            if len(c)>40: (q if i%5==0 else p).line(c[::4,::-1],1.2 if i%5==0 else .6,.35)
    p.flush(vig); q.flush(vig)
    P = spline([(20,840),(130,800),(215,650),(330,680),(400,600),(432,562)],24); k=a.pen('red',1.2); k.line(P,2.4,.3,dash=(15,11)); k.flush()
    k=a.pen('sepia',.9); k.line(spline([(450,545),(620,400),(850,330),(1060,425)],24),1.5,.3,dash=(5,10)); k.flush()
    a.gouache(np.exp(-((XX-440)**2+(YY-540)**2)/(2*30**2)),PAPER,.75); a.person(436,570,70,arms=[(463,530)],k=1.9); k=a.pen(a=1.3); k.line([(463,508),(465,571)],1.6,.1); k.flush()
    k=a.pen('gold',.1); a.draft([(1090,440,300)],[[(1090,60),(1090,840)],[(720,440),(1540,440)]],a=.5)
    cx,cy=1465,130; k=a.pen(a=1)
    for i in range(8):
        t=i*np.pi/4; R=62 if i%2==0 else 32; k.line([(cx+R*np.sin(t),cy-R*np.cos(t)),(cx+9*np.sin(t+.8),cy-9*np.cos(t+.8)),(cx,cy)],1,.2); k.line([(cx+R*np.sin(t),cy-R*np.cos(t)),(cx+9*np.sin(t-.8),cy-9*np.cos(t-.8))],1,.2)
    k.line(circle(cx,cy,40),.7,.2); k.flush(); return a

def s04():  # Reasoning: a labyrinth grown by reaction-diffusion inside a head
    a = Art(4); r = a.r
    face = spline([(905,112),(770,72),(620,92),(510,170),(458,275),(448,350),(425,402),(372,488),(384,508),(420,520),(410,552),(424,572),(408,596),(424,622),(424,668),(470,706),(560,700),(622,716),(650,790),(640,898)],16)
    back = spline([(905,112),(1035,185),(1102,310),(1092,450),(1025,565),(970,660),(968,770),(1010,898)],16)
    head = poly(np.vstack([face[::-1],back[1:]])); brain = poly(spline([(552,330),(562,235),(640,165),(765,130),(900,160),(1005,240),(1048,355),(1020,460),(935,520),(860,505),(795,548),(715,520),(625,500),(560,430)],20,True))
    a.glaze(circle(780,440,600,330),'ochre',.35,ragged=55,blooms=4,soft=14,grad=smooth(15,130,np.minimum(YY,H-YY))); a.wash(head,'sage',.5,ragged=3,blooms=3,grad=smooth(900,560,YY)*.8+.1); a.wash(head*smooth(620,960,XX+YY*.2),'moss',.4,ragged=6,soft=14,grad=smooth(900,600,YY))
    u = noise(16,91,2)
    for _ in range(120): u = np.tanh(9*(blur(u,5.2)-blur(u,9.4)))
    inside = blur(brain,2)>.5; core = cv2.erode(inside.astype(np.uint8),np.ones((9,9)))>0
    wall = ((u>-.08)&core)|(inside&~core); a.lift(brain,1); a.wash(brain,'amber',.2,ragged=1)
    a.wash(wall.astype(np.float32),'moss',.95,ragged=.6,soft=1.1,edge=1.1,var=.5,vs=70); sh=np.roll(wall,(5,5),(0,1))&~wall&inside; a.wash(sh.astype(np.float32),'umber',.6,ragged=0,soft=1.5)
    p=a.pen(a=1.1); 
    for c in measure.find_contours(blur(wall.astype(np.float32),1.2),.5): 
        if len(c)>20: p.line(c[::3,::-1],1.1,.3)
    p.flush()
    # longest corridor walk, by breadth-first search
    from collections import deque
    free = (cv2.erode((~wall&inside).astype(np.uint8),np.ones((3,3)))>0)[::3,::3]; lab = measure.label(free,connectivity=1); cnt=np.bincount(lab.ravel()); cnt[0]=0; best=lab==cnt.argmax()
    def bfs(s0):
        D={s0:None}; Q=deque([s0]); last=s0
        while Q:
            last=Q.popleft()
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                n=(last[0]+d[0],last[1]+d[1])
                if n not in D and 0<=n[0]<best.shape[0] and 0<=n[1]<best.shape[1] and best[n]: D[n]=last; Q.append(n)
        return last,D
    s0=tuple(np.argwhere(best)[0]); e1,_=bfs(s0); e2,D=bfs(e1); P=[]; n=e2
    while n: P.append((n[1]*3+1,n[0]*3+1)); n=D[n]
    P=np.array(P,float); P=np.c_[np.convolve(np.pad(P[:,0],6,'edge'),np.ones(13)/13,'valid'),np.convolve(np.pad(P[:,1],6,'edge'),np.ones(13)/13,'valid')]
    k=a.pen('amber',1); k.line(P,7,0); gl=k.mask(); a.gouache(np.clip(blur(gl,8)*1.6,0,1),C['amber'],.75); a.gouache(gl,hexc('#ffcf6b'),.95)
    ex,ey=P[0]; a.gouache(np.exp(-((XX-ex)**2+(YY-ey)**2)/(2*34**2)),hexc('#ffe9b0'),.85); a.person(ex,ey+12,38,k=2.2)
    p=a.pen(a=1.25); p.line(face,2.2,.7); p.line(back,2,.7); p.line(spline([(524,378),(498,392),(472,386)],10),1.8,.3); p.line(spline([(532,340),(500,326),(464,334)],10),1.4,.3); p.line(spline([(424,572),(446,570),(462,576)],8),1.5,.3); p.line(spline([(398,512),(416,498),(428,506)],8),1.2,.3); p.flush()
    a.draft([(770,340,300),(770,340,400)],[[(770,10),(770,880)],[(200,340),(1400,340)],[(420,10),(1240,830)]]); a.splat(1200,560,150,40,'sage',.8); a.splat(260,240,90,24,'ochre',.8); return a

def s05():  # BYOA: one person, a sky full of kites on strings
    a = Art(5); r = a.r; one=np.ones((H,W),np.float32)
    cloud = smooth(-.1,.6,noise(230,14,5)); a.wash(one,'slate',.85,ragged=0,edge=0,grad=(1-cloud*.85)*smooth(760,60,YY),var=.4,blooms=6); a.wash(one,'indigo',.55,ragged=0,edge=0,grad=(1-cloud)*smooth(420,0,YY)); a.wash(one,'coral',.55,ragged=0,edge=0,grad=np.exp(-((YY-690)/110)**2),blooms=2); a.wash(one,'amber',.5,ragged=0,edge=0,grad=np.exp(-((YY-745)/60)**2))
    for y,am,sc,k,c in [(735,36,330,.5,'slate'),(775,26,260,.75,'indigo')]: R=ridge(y,am,sc,int(y)+3); a.wash(under(R),c,k,grad=mist(R,90))
    hill=ridge(850,8,260,8); hill[:,1]-=95*np.exp(-((hill[:,0]-330)/260)**2); a.lift(under(hill),.8); a.wash(under(hill),'umber',1.0,blooms=1); a.wash(under(hill),'moss',.6)
    px=330; py=np.interp(px,hill[:,0],hill[:,1])+4; hx,hy=px+46,py-128
    K=[(560,250,58),(720,420,50),(790,170,66),(930,320,60),(1010,120,50),(1090,470,46),(1150,250,70),(1310,390,56),(1330,140,62),(1470,280,52),(1500,500,40),(900,560,38),(430,110,46)]
    cols=['rust','ochre','teal','red','ochre','coral','rust','teal','ochre','red','rust','ochre','teal']; p=a.pen(a=.95)
    for i,(x,y,s) in enumerate(K):
        mx,my=(hx+x)/2,(hy+y)/2; sag=np.hypot(x-hx,y-hy)*.13; p.line(spline([(hx,hy),(mx+sag*.4,my+sag),(x,y)],30),.8,.2)
    p.flush()
    for i,(x,y,s) in enumerate(K):
        t=np.arctan2(y-hy,x-hx)+np.pi/2+r.uniform(-.25,.25); rot=lambda P:[(x+s*(u*np.cos(t)-v*np.sin(t)),y+s*(u*np.sin(t)+v*np.cos(t))) for u,v in P]
        D=rot([(0,-1),(.68,-.25),(0,1.15),(-.68,-.25)]); a.lift(poly(D)); a.wash(poly(D),cols[i],.85,ragged=1.2,edge=.9,var=.6,vs=50)
        a.wash(poly(rot([(0,-1),(.68,-.25),(0,1.15)])),cols[i],.5,ragged=1); q=a.pen(a=1.2); q.line(D,1.6,.4,closed=True); q.line(rot([(0,-1),(0,1.15)]),1,.3); q.line(rot([(-.68,-.25),(.68,-.25)]),1,.3)
        g=rot([(0,-.25)])[0]; q.line(gear(*g,s*.24,8),1.1,.1,closed=True); q.line(circle(*g,s*.09,n=16),1,.1)
        T=[rot([(np.sin(j*1.25+i)*.22,1.15+j*.33)])[0] for j in range(8)]; q.line(spline(T,10),1.1,.3); q.flush()
        a.wash(poly(*[circle(u,v,s*.09,s*.05,rot=j*50,n=14) for j,(u,v) in enumerate(T[1:])]),cols[i],1,ragged=.6)
    a.person(px,py,160,arms=[(hx,hy)],k=1.9); q=a.pen(); q.line(hill,1.5); [q.line([(x,y),(x+r.uniform(-4,5),y-r.uniform(8,20))],.8,.3) for x,y in zip(hill[::3,0],hill[::3,1]+4)]; q.flush(); a.draft([(1010,320,310)],[[(1010,20),(1010,700)]],a=.45); return a
