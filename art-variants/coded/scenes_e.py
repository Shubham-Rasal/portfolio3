from parts import *

def s31():  # Making SAM fast: the balloon climbs by dropping what it never needed to carry
    a=Art(31); r=a.r; cloudsky(a,'teal','coral',640,.6)
    for y,am,k,c in ((690,40,.5,'slate'),(755,28,.7,'indigo'),(820,18,.85,'deep')): R=ridge(y,am,260,y); a.wash(under(R),c,k,ragged=3,grad=.35+.65*mist(R,80)); 
    cx,cy,R=640,285,215; a.draft([(cx,cy,290),(cx,cy,390)],[[(cx,20),(cx,860)]],a=.35)
    v=np.linspace(0,1,60); wid=R*np.where(v<.5,np.sqrt(np.clip(1-(1-2*np.clip(v,0,.5))**2,0,1)),1-np.clip((v-.5)/.5,0,1)**1.7*.84); wid[0]=0; yy=cy-R+v*(2*R+70); cols=['coral','ochre','teal','ochre','coral','teal','ochre','coral']; es=np.sin(np.linspace(-np.pi/2,np.pi/2,9)); G=[]
    for i in range(8): g=np.vstack([np.c_[cx+wid*es[i],yy],np.c_[cx+wid*es[i+1],yy][::-1]]); solid_(a,g,cols[i],.95,vs=80); G.append(g)
    env=np.vstack([np.c_[cx-wid,yy],np.c_[cx+wid,yy][::-1]]); a.wash(poly(env)*smooth(-60,R,(XX-cx)+(YY-cy)*.35),'umber',.55,ragged=1,edge=0); a.gouache(blur(poly(circle(cx-95,cy-85,30,70,28)),18),PAPER,.55); outline(a,G,1.3); outline(a,[env],2)
    by=yy[-1]+82; sk=[(cx-wid[-1]-4,yy[-1]-2),(cx+wid[-1]+4,yy[-1]-2),(cx+wid[-1]-3,yy[-1]+16),(cx-wid[-1]+3,yy[-1]+16)]; solid_(a,sk,'rust',1.1); outline(a,[sk],1.5); q=a.pen(a=1.1); [q.line([(cx+u*wid[-1],yy[-1]+14),(cx+u*44,by)],1.3,.2) for u in (-1,-.4,.4,1)]; q.flush(); glow(a,cx,yy[-1]+38,16,'amber',.9)
    bk=spline([(cx-48,by),(cx+48,by),(cx+38,by+66),(cx-38,by+66)],10,False); bk=np.array([(cx-48,by),(cx+48,by),(cx+38,by+66),(cx-38,by+66)]); a.sil([circle(cx-14,by-26,9,10),spline([(cx-28,by+4),(cx-22,by-16),(cx-6,by-16),(cx,by+4)],8,True)],[((cx-6,by-10),(cx+20,by-2),6,4)],60,'night',1.8); solid_(a,bk,'ochre',1.2); m=poly(bk); q=a.pen(a=.8); [q.line([(cx-50,by+j*11),(cx+50,by+j*11)],1,.6) for j in range(1,6)]; [q.line([(cx+u*10,by),(cx+u*8,by+66)],.9,.4) for u in range(-4,5)]; q.flush(m); outline(a,[bk],2)
    # film strip streaming behind
    c0=resample(spline([(cx+44,by+30),(790,640),(900,560),(1030,600),(1130,700),(1260,690),(1370,590),(1490,600),(1660,520)],30),6); d=np.gradient(c0,axis=0); n=np.c_[-d[:,1],d[:,0]]/np.hypot(*d.T)[:,None]; w=np.minimum(33,6+np.arange(len(c0))*.9)[:,None]; strip=np.vstack([c0+n*w,(c0-n*w)[::-1]]); a.wash(strip+np.array([6,12]),'umber',.35,ragged=3,soft=9); solid_(a,strip,'night',1.7,ragged=.5); fr=[]; ho=[]
    for i in range(14,len(c0)-9,10):
        z=w[i,0]*.60; fr.append([c0[i]+n[i]*z,c0[i+8]+n[i+8]*z,c0[i+8]-n[i+8]*z,c0[i]-n[i]*z])
        for j in (1,4,7): 
            for s in (-1,1): p=c0[i+j]+s*n[i+j]*w[i+j]*.82; t=d[i+j]/np.hypot(*d[i+j]); ho.append([p+t*4+n[i+j]*2.6,p-t*4+n[i+j]*2.6,p-t*4-n[i+j]*2.6,p+t*4-n[i+j]*2.6])
    a.gouache(many(ho),PAPER,.95); a.gouache(many(fr),PAPER,.96)
    for k,f in enumerate(fr): f=np.array(f); fm=poly(f); a.wash(fm,['coral','amber','teal','rose','slate'][k%5],.7,ragged=.4); y0=f[:,1].max(); a.wash(fm*smooth(-6,6,YY-(f[:,1].mean()+6*np.sin(XX/9+k))),['violet','moss','deep','rust','indigo'][k%5],.7,ragged=.6)
    outline(a,[strip],1.5)
    for x,y,s,t in ((560,690,1.,.25),(700,760,.9,-.3),(500,790,.85,.5),(610,812,.72,-.15)):
        f=place(x,y,26*s,t); b=f(spline([(-.35,-.9),(.35,-.9),(1,.3),(.7,1.1),(-.7,1.1),(-1,.3)],8,True)); solid_(a,b,'ochre',.9); a.wash(poly(b)*smooth(-5,22,XX-x),'umber',.6,ragged=1); k_=f([(-.5,-1.35),(0,-.95),(.5,-1.35),(.35,-.85),(-.35,-.85)]); solid_(a,k_,'rust',1); outline(a,[b,k_],1.5); q=a.pen(a=.6); [q.line([(x+u*s,y-44*s),(x+u*s,y-(74+8*(u%3))*s)],1.1,.2) for u in (-12,0,12)]; q.flush()
    q=a.pen(a=.9); [q.line(spline([(x-w_,y-w_*.35),(x-w_*.4,y-w_*.5),(x,y),(x+w_*.4,y-w_*.5),(x+w_,y-w_*.35)],8),1.4,.2) for x,y,w_ in ((1160,250,24),(1230,290,16),(1090,300,13))]; q.flush(); return a

def s32():  # Fix the agent: the clockwork bird on the bench, opened up
    a=Art(32); r=a.r; a.glaze(circle(800,400,640,340),'teal',.34,ragged=70,soft=22,blooms=5,grad=smooth(10,120,YY)); a.draft([(760,400,300),(760,400,395)],[[(760,20),(760,720)],[(240,400),(1400,400)]],a=.45)
    bt=722; bench=[(-20,bt),(1620,bt),(1620,920),(-20,920)]; solid_(a,bench,'umber',.9,vs=130,ragged=1.5); q=a.pen(a=.6); [q.line(spline([(-20,y+r.normal(0,3)),(400,y+r.normal(0,5)),(900,y+r.normal(0,5)),(1620,y+r.normal(0,3))],20),1,.6) for y in np.arange(bt+18,900,17)]; q.line([(-20,bt),(1620,bt)],2.2,.4); q.flush()
    a.wash(circle(770,bt+16,190,16),'night',.9,ragged=4,soft=8); base=[(690,bt+10),(850,bt+10),(826,bt-16),(714,bt-16)]; solid_(a,base,'ochre',1.1); outline(a,[base],1.8)
    q=a.pen(a=1.3); [q.line(P,5,.2) for P in ([(738,580),(728,650),(742,bt-16)],[(800,582),(806,650),(794,bt-16)])]; q.flush()
    tail=[np.array([(500,455),(500+dx*.98,455+dy-16),(500+dx,455+dy+14),(520,500)]) for dx,dy in ((-215,-30),(-228,32),(-205,92))]
    for T,c in zip(tail,('teal','deep','teal')): solid_(a,T,c,1.); outline(a,[T],1.7); q=a.pen(a=.8); q.line([(T[0]+T[3])/2,(T[1]+T[2])/2],1,.2); q.flush()
    body=spline([(470,470),(560,370),(690,330),(810,290),(850,205),(930,160),(1015,185),(1048,260),(1030,350),(1000,470),(900,570),(760,600),(600,560)],16,True); a.wash(body+np.array([8,16]),'umber',.4,ragged=3,soft=12); solid_(a,body,'teal',1.05,vs=90,blooms=3); bm=poly(body); a.wash(bm*smooth(430,620,YY),'deep',.8,ragged=2,edge=0); a.wash(bm*np.exp(-(((XX-985)/80)**2+((YY-420)/110)**2)),'coral',.9,ragged=2,edge=0); outline(a,[body],2.4)
    q=a.pen(a=.75); [q.line(spline(P,10),1.1,.2) for P in ([(822,292),(900,330),(1032,340)],[(560,372),(545,460),(600,560)])]; rv=[(x,y) for x,y in [(845,306),(885,322),(930,332),(975,337),(1015,338),(556,395),(551,430),(552,470),(562,510),(580,542)]]; [q.line(circle(x,y+9,3.2,n=12),1.1,.1,closed=True) for x,y in rv]; q.flush()
    bk=[(1040,232),(1135,262),(1044,286)]; solid_(a,bk,'ochre',1.2); outline(a,[bk],1.8); q=a.pen(a=1); q.line([(1042,259),(1130,262)],1.2,.1); q.flush(); solid_(a,circle(965,238,27),'ochre',1.1); a.gouache(circle(965,238,18),PAPER,1); a.wash(circle(968,239,11),'night',2.4,ragged=.3); a.gouache(circle(964,234,3.4),PAPER,1); outline(a,[circle(965,238,27),circle(965,238,18)],1.6)
    ox,oy,OR=745,455,122; op=poly(circle(ox,oy,OR,n=140)); a.lift(op); a.wash(op,'night',1.5,ragged=.5); glow(a,ox,oy,75,'amber',.75); a.gouache(0*op,PAPER,0); a.wash(poly(circle(ox,oy,OR+13,n=140))*(1-op),'ochre',1.3,ragged=.4); outline(a,[circle(ox,oy,OR+13,n=140),circle(ox,oy,OR,n=140)],1.9)
    def gr(x,y,R,t,c,rot,k=1.1,cl=None):
        g=gear(x,y,R,t,rot); m=poly(g)*(1-poly(circle(x,y,R*.2))); m=m if cl is None else m*cl
        for j in range(5): m=m*(1-poly(circle(x+np.cos(rot+j*1.2566)*R*.5,y+np.sin(rot+j*1.2566)*R*.5,R*.14)))
        a.wash(np.roll(m,(6,5),(0,1)),'night',.6,ragged=1,soft=4); a.lift(m); a.wash(m,c,k,ragged=.4,var=.7,vs=40); q=a.pen(a=1.2); q.line(g,1.4,.1,closed=True); q.line(circle(x,y,R*.2),1.2,.1); [q.line(circle(x+np.cos(rot+j*1.2566)*R*.5,y+np.sin(rot+j*1.2566)*R*.5,R*.14,n=16),1,.1) for j in range(5)]; q.flush(cl)
    gr(705,430,62,16,'ochre',.1,1.2,op); gr(802,487,46,12,'rust',.35,1.1,op); gr(790,397,34,10,'slate',.2,1,op); gr(712,527,36,10,'amber',.1,1.2,op)
    # the panel that came off, the key, tools
    lid=circle(1245,bt+34,118,24,-3); a.wash(lid+np.array([6,14]),'night',.8,ragged=2,soft=6); solid_(a,lid,'teal',1.05); outline(a,[lid,circle(1245,bt+31,104,18,-3)],1.7); q=a.pen(a=1); [q.line(circle(1245+np.cos(t)*110,bt+33+np.sin(t)*20,3,2,n=10),1,.1,closed=True) for t in np.linspace(0,6.283,9)[:-1]]; q.flush()
    kx,ky=640,262; st=[(kx-6,ky),(kx+6,ky),(kx+10,ky+90),(kx-3,ky+92)]; solid_(a,st,'ochre',1.2); outline(a,[st],1.6); loops=[circle(kx-36,ky-14,36,25,14),circle(kx+36,ky-14,36,25,-14)]; m=many(loops)*(1-poly(circle(kx-38,ky-14,19,11,14)))*(1-poly(circle(kx+38,ky-14,19,11,-14))); a.lift(m); a.wash(m,'ochre',1.2,ragged=.4); outline(a,loops+[circle(kx-38,ky-14,19,11,14),circle(kx+38,ky-14,19,11,-14)],1.6)
    f=place(300,800,1,-.12); a.wash(f(rrect(-150,-12,170,20,8))+np.array([4,10]),'night',.7,ragged=2,soft=6); h=f(rrect(-160,-19,-20,19,15)); sh=f([(-20,-6),(140,-6),(158,-10),(178,-3),(178,3),(158,10),(140,6),(-20,6)]); solid_(a,h,'red',1.15); solid_(a,sh,'slate',.9); outline(a,[h,sh],1.7); q=a.pen(a=.9); [q.line(f([(-148,v),(-34,v)]),1.1,.2) for v in (-8,2,11)]; q.flush()
    for x,y,R,t,c in ((985,822,40,11,'ochre'),(1075,846,24,8,'rust'),(560,836,30,9,'slate')): gr(x,y,R,t,c,.2)
    sc=[(1420,835),(1465,812),(1500,846),(640,808),(890,858)]
    for x,y in sc: c=circle(x,y,9,7); solid_(a,c,'ochre',1.1); outline(a,[c,[(x-6,y-3),(x+6,y+3)]],1.2)
    nt=[(1185,130),(1235,95),(1310,150)]; q=a.pen(a=.95); [q.line(P,2.2,.1) for x,y,s in ((1200,205,1),(1275,150,1.25)) for P in ([(x+9*s,y),(x+9*s,y-52*s)],[(x+9*s,y-52*s),(x+46*s,y-60*s)],[(x+46*s,y-60*s),(x+46*s,y-8*s)])]; q.flush(); no=[circle(x+dx*s,y+dy*s,11*s,8*s,-20) for x,y,s in ((1200,205,1),(1275,150,1.25)) for dx,dy in ((0,2),(37,-6))]; a.wash(many(no),'night',1.8,ragged=.4); outline(a,no,1.2); return a

def s33():  # Page-table fine-tuning: the book stays the same, two of its pages trade places
    a=Art(33); r=a.r; a.glaze(circle(800,330,600,290),'teal',.32,ragged=70,soft=22,blooms=4,grad=smooth(10,120,YY)); a.glaze(circle(800,700,640,140),'ochre',.32,ragged=60,soft=20); a.draft([(800,330,250),(800,330,340)],[[(800,20),(800,640)],[(300,330),(1300,330)]],a=.4)
    top=lambda s:spline([(800,600),(800+s*120,540),(800+s*300,536),(800+s*520,580)],14); bot=lambda s:spline([(800,812),(800+s*120,752),(800+s*310,750),(800+s*580,796)],14)
    cv=np.array([(255,604),(1345,604),(1420,826),(800,848),(180,826)]); a.wash(cv+np.array([0,16]),'umber',.6,ragged=5,soft=12); solid_(a,cv,'indigo',1.2); outline(a,[cv],2)
    cs=['coral','teal','ochre','slate']; hole={-1:(2,1),1:(3,2)}; slots={}
    for s in (-1,1):
        for k in range(4,-1,-1): pg=np.vstack([top(s)+[0,k*5],(bot(s)+[0,k*5])[::-1]]); a.lift(poly(pg)); a.wash(pg,'ochre',.16+.03*k,ragged=.4); outline(a,[pg],1.1 if k else 1.8)
        a.wash(poly(pg)*np.exp(-np.abs(XX-800)/55),'umber',.75,ragged=0,edge=0); T,B=top(s),bot(s); p=lambda u,v:T[int(round(u*(len(T)-1)))]*(1-v)+B[int(round(u*(len(B)-1)))]*v; lines=[]
        for i in range(6):
            for j in range(4):
                u,v=.13+i*.137,.09+j*.215; c=[p(u+.112*t,v) for t in np.linspace(0,1,6)]+[p(u+.112*t,v+.165) for t in np.linspace(1,0,6)]
                if (i,j)==hole[s]: slots[s]=c; continue
                solid_(a,c,'slate',.28,ragged=.4,edge=.5); lines.append(c)
        outline(a,lines,1.)
        a.wash(slots[s],'night',1.7,ragged=.4); outline(a,[slots[s]],1.8)
    # the two loose pages, crossing over the book, each bound for the other's place
    sheets=[]
    for x,y,t,c in ((585,300,-.2,'coral'),(1015,235,.17,'teal')):
        f=place(x,y,1.,t); e=lambda v,b:[(u,v+b*np.sin((u+112)/224*np.pi)) for u in np.linspace(-112,112,14)]; P=f(e(-76,-16)+e(76,-16)[::-1]); a.wash(P+np.array([12,20]),'umber',.4,ragged=3,soft=11); solid_(a,P,c,.95,vs=80); a.wash(poly(P)*smooth(-20,110,(XX-x)*.8+(YY-y)),'umber',.35,ragged=1,edge=0); q=a.pen(a=.95)
        for v in range(-44,60,22): q.line(f([(u,v-14*np.sin((u+112)/224*np.pi)) for u in np.linspace(-86,86-(40 if v==44 else r.uniform(0,18)),14)]),1.7,.5)
        q.line(P,2.1,.3,closed=True); q.flush(); sheets.append((x,y))
    L,R=np.mean(slots[-1],0),np.mean(slots[1],0); q=a.pen('rust',1.25); q2=a.pen('deep',1.25)
    for pen,pts in ((q,[(648,398),(730,470),(900,500),(R[0]-12,R[1]-20)]),(q2,[(948,330),(870,430),(700,470),(L[0]+14,L[1]-20)])):
        c=spline(pts,24); pen.line(c,2.6,.4,dash=(22,12)); d=c[-1]-c[-6]; d/=np.hypot(*d); n=np.array([-d[1],d[0]]); [pen.line([c[-1],c[-1]-d*24+n*z*13],2.8,.2) for z in (-1,1)]
    q.flush(); q2.flush(); a.splat(800,180,200,36,'ochre',.6,6); return a
