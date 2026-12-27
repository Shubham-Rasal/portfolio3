"""Watercolor + ink on paper, simulated with plain math. No image models."""
import numpy as np, cv2
cv2.setNumThreads(2)
W, H = 1600, 900
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
hexc = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], np.float32) / 255
PAPER = hexc('#f5e8d5')
C = {k: hexc(v) for k, v in dict(
    rust='#b5522b', ochre='#d09a3a', amber='#eeb04a', teal='#2f7f80', deep='#0f4f5c', slate='#6b8094',
    indigo='#2f4468', night='#1b2444', sage='#8ba07a', moss='#5c7348', coral='#e07b62', rose='#dba093',
    umber='#5a4334', sepia='#4a3527', gold='#e6c46a', violet='#5d4a78', red='#c0301f', grey='#a3a8a8').items()}

def col(c): return C[c] if isinstance(c, str) else np.asarray(c, np.float32)
def absorb(c): return -np.log(np.clip(col(c), .02, .995))
def blur(m, s): return cv2.GaussianBlur(m, (0, 0), s) if s > 0 else m

def noise(scale, seed, octaves=4, shape=(H, W)):
    r = np.random.default_rng(seed); out = np.zeros(shape, np.float32); a = 1.
    for _ in range(octaves):
        g = r.standard_normal((int(shape[0]/scale)+4, int(shape[1]/scale)+4)).astype(np.float32)
        big = cv2.resize(g, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC) if scale > 1 else g
        out += a*big[:shape[0], :shape[1]]; a *= .5; scale = max(scale/2, 1)
    return (out-out.mean())/(2*out.std())

def noise1(n, scale, seed, octaves=4):
    r = np.random.default_rng(seed); o = np.zeros(n); a = 1.; x = np.arange(n)
    for _ in range(octaves):
        k = int(n/scale)+4; g = r.standard_normal(k)
        t = x/scale; i = t.astype(int); f = t-i; f = f*f*(3-2*f)
        o += a*(g[i]*(1-f)+g[i+1]*f); a *= .5; scale = max(scale/2, 2)
    return o/1.6

def spline(p, n=24, closed=False):
    p = np.asarray(p, float)
    q = np.vstack([p[-1:], p, p[:2]]) if closed else np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]])
    t = np.linspace(0, 1, n, endpoint=False)[:, None]; out = []
    for i in range(1, len(q)-2):
        a, b, c, d = q[i-1:i+3]
        out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    out = np.vstack(out)
    return out if closed else np.vstack([out, p[-1:]])

def resample(p, step=6):
    p = np.asarray(p, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    n = max(int(d[-1]/step), 2); s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]

def circle(cx, cy, r, ry=None, rot=0, n=90, a0=0, a1=360):
    t = np.radians(np.linspace(a0, a1, n)); x, y = r*np.cos(t), (ry or r)*np.sin(t); k = np.radians(rot)
    return np.c_[cx+x*np.cos(k)-y*np.sin(k), cy+x*np.sin(k)+y*np.cos(k)]

def poly(*ps):
    m = np.zeros((H, W), np.uint8)
    for p in ps: cv2.fillPoly(m, [np.round(np.asarray(p)*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    return m.astype(np.float32)/255

def smooth(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)

class Art:
    def __init__(s, seed=0):
        s.seed = seed*1000; s.r = np.random.default_rng(seed)
        s.tooth = noise(3, 77, 2)*.6+noise(9, 78, 2)*.4
        s.img = np.ones((H, W, 3), np.float32)*PAPER
    def nxt(s): s.seed += 7; return s.seed
    # --- pigment -------------------------------------------------------
    def wash(s, m, c, k=1., ragged=10, edge=.7, gran=.22, var=.4, soft=1.2, grad=None, blooms=0, vs=170):
        if not isinstance(m, np.ndarray) or m.shape != (H, W): m = poly(m)
        q = s.nxt()
        if ragged:
            dx = noise(70, q, 4)*ragged+noise(9, q+1, 2)*ragged*.22; dy = noise(70, q+2, 4)*ragged+noise(9, q+3, 2)*ragged*.22
            m = cv2.remap(m, XX+dx, YY+dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        m = blur(m, soft); rim = np.clip(m-blur(m, 6), 0, 1)
        d = m*(.8+var*noise(vs, q+4, 5))
        for _ in range(blooms):                                   # backruns: pale centre, dark crinkled ring
            ys, xs = np.where(m > .6)
            if not len(ys): break
            i = s.r.integers(len(ys)); R = s.r.uniform(35, 110)
            rr = np.hypot(XX-xs[i], YY-ys[i])+noise(26, s.nxt(), 4)*R*.28
            d = d*(1-.45*smooth(R, R*.35, rr))+m*.28*np.exp(-((rr-R)/3.2)**2)
        d = np.clip(d, 0, None)*(1+gran*s.tooth)+rim*edge
        if grad is not None: d = d*grad
        s.img *= np.exp(-np.clip(d, 0, None)[..., None]*k*absorb(c))
    def glaze(s, m, c, k=1., n=3, **kw):
        rg = kw.pop('ragged', 16)
        for i in range(n): s.wash(m, c, k/n*1.1, ragged=rg*(1+.5*i), **kw)
    def splat(s, x, y, spread, n, c, k=.8, rmax=9):
        ps = []
        for _ in range(n):
            a, d = s.r.uniform(0, 2*np.pi), abs(s.r.normal(0, spread)); r = min(s.r.lognormal(.5, .75), rmax)
            ps.append(circle(x+np.cos(a)*d, y+np.sin(a)*d, r, r*s.r.uniform(.8, 1.1), n=20))
        s.wash(poly(*ps), c, k, ragged=2, soft=.6)
    def gouache(s, m, c, a=1.):
        if not isinstance(m, np.ndarray) or m.shape != (H, W): m = poly(m)
        m = np.clip(m*a*(1+.12*s.tooth), 0, 1)[..., None]; s.img = s.img*(1-m)+col(c)*m
    def lift(s, m, a=1.): s.gouache(m, PAPER, a)
    def pen(s, c='sepia', a=1.): return Pen(s, c, a)
    # --- drafting marks ---------------------------------------------------
    def draft(s, circles=(), lines=(), c='sepia', a=.38):
        p = s.pen(c, a)
        for cx, cy, r in circles:
            p.line(circle(cx, cy, r, n=200), .6, wob=.3); [p.dot(cx+dx, cy+dy, 1.8) for dx, dy in ((0, 0), (r, 0), (-r, 0), (0, r), (0, -r))]
        for l in lines: p.line(l, .6, wob=.3, dash=(16, 5))
        p.flush()
    def sil(s, polys, limbs=(), size=100, c='sepia', k=1.6, halo=.9):
        """organic silhouette: union of shapes, softened so joints melt together"""
        m = np.zeros((H, W), np.float32)
        for q in polys: m = np.maximum(m, poly(q))
        for p, q, w0, w1 in limbs:
            p, q = np.array(p, float), np.array(q, float); d = (q-p)/max(np.hypot(*(q-p)), 1e-6); n = np.array([-d[1], d[0]])
            m = np.maximum(m, poly([p+n*w0/2, q+n*w1/2, q-n*w1/2, p-n*w0/2], circle(*p, w0/2, n=14), circle(*q, w1/2, n=14)))
        m = smooth(.33, .62, blur(m, max(size*.011, .5))); s.lift(m, halo); s.wash(m, c, k, ragged=.5, soft=.35, edge=.3, var=.45, vs=30)
    def person(s, x, y, h, arms=(), hat=False, flip=1, c='sepia', k=1.6, step=.05, bend=0.):
        f = lambda P: [(x+flip*(u-bend*v*v)*h, y+v*h) for u, v in P]
        coat = spline(f([(-.035, -.845), (.035, -.845), (.088, -.80), (.092, -.68), (.082, -.55), (.12, -.38), (.15, -.25), (.03, -.225), (-.125, -.25), (-.1, -.4), (-.078, -.55), (-.095, -.68), (-.088, -.80)]), 8, True)
        hd = f([(.008, -.925)])[0]; P = [coat, circle(*hd, .047*h, .06*h, n=24)]
        A = lambda a, b, w0, w1: (f([a])[0], f([b])[0], w0*h, w1*h)
        L = [A((-.04, -.3), (-.05-step, -.02), .075, .045), A((.045, -.3), (.05+step, -.02), .075, .045), A((-.05-step, -.012), (-.015-step, -.008), .03, .026), A((.05+step, -.012), (.09+step, -.008), .03, .026), A((0, -.88), (0, -.8), .045, .06)]
        if hat: P += [circle(hd[0], hd[1]-.03*h, .115*h, .02*h, n=24), f([(-.05, -.95), (.062, -.95), (.05, -1.02), (-.036, -1.02)])]
        for hx, hy in arms:
            sx, sy = f([(.05, -.77)])[0]; mx, my = (sx+hx)/2, (sy+hy)/2+.035*h; L += [((sx, sy), (mx, my), .062*h, .05*h), ((mx, my), (hx, hy), .05*h, .032*h)]
        s.sil(P, L, h, c, k)
    def save(s, path, inset=20):
        # deckled brush edge: paint stops raggedly, pigment pools at the rim
        e = np.minimum.reduce([XX, YY, W-1-XX, H-1-YY]); q = s.nxt()
        g = e-inset+noise(120, q, 3)*13+noise(14, q+1, 3)*4.5
        f = smooth(-1.5, 2, g)[..., None]; pool = np.exp(-np.clip(g, 0, None)/5)[..., None]*.35
        out = PAPER*np.exp(np.log(np.clip(s.img, 1e-3, 1)/PAPER)*(1+pool))*(1+.022*s.tooth[..., None]*smooth(0, 30, e)[..., None])
        out = PAPER*(1-f)+out*f
        cv2.imwrite(path, (np.clip(out, 0, 1)[..., ::-1]*255+.5).astype(np.uint8))

class Pen:
    def __init__(s, art, c, a): s.art, s.c, s.a = art, c, a; s.b = np.zeros((2*H, 2*W), np.uint8)
    def line(s, p, w=1.4, wob=.9, taper=0., dash=None, v=255, closed=False):
        p = np.asarray(p, float)
        if closed: p = np.vstack([p, p[:1]])
        p = resample(p, 5); n = len(p); q = s.art.nxt()
        if wob: p = p+np.c_[noise1(n, 14, q), noise1(n, 14, q+1)]*wob
        t = np.linspace(0, 1, n); pr = (1+.35*noise1(n, 22, q+2))*(1 if not taper else np.clip(np.minimum(t, 1-t)/taper, .15, 1))
        P = np.round(p*32).astype(np.int32)
        for i in range(n-1):
            if dash and (i*5) % sum(dash) >= dash[0]: continue
            cv2.line(s.b, tuple(map(int, P[i])), tuple(map(int, P[i+1])), v, max(1, int(round(w*2*pr[i]))), cv2.LINE_AA, 4)
    def dot(s, x, y, r): cv2.circle(s.b, (round(x*32), round(y*32)), round(r*32), 255, -1, cv2.LINE_AA, 4)
    def mask(s): return cv2.resize(s.b, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)/255
    def flush(s, clip=None, opaque=0., light=False):
        m = s.mask()*np.clip(1-.28*s.art.tooth+.25*noise(40, s.art.nxt(), 3), .35, 1.25)
        if clip is not None: m = m*clip
        if light: return s.art.gouache(np.clip(m, 0, 1), col(s.c), s.a)
        if opaque: s.art.lift(np.clip(m, 0, 1), opaque)
        s.art.img *= np.exp(-m[..., None]*s.a*absorb(s.c))

def ridge(y, amp, scale, seed, slope=0.):
    x = np.arange(0, W+8, 4.); return np.c_[x, y+slope*x-amp*noise1(len(x), scale/4, seed, 6)]
def under(r): return np.vstack([r, [[W+8, H+8], [0, H+8]]])
def mist(r, depth): return np.exp(-np.clip(YY-np.interp(np.arange(W), r[:, 0], r[:, 1])[None].astype(np.float32), 0, None)/depth)
def gear(cx, cy, r, teeth, rot=0., d=.16):
    t = np.linspace(0, 2*np.pi, teeth*4, endpoint=False)+rot; k = np.tile([1, 1, 1-d, 1-d], teeth); return np.c_[cx+r*k*np.cos(t), cy+r*k*np.sin(t)]
