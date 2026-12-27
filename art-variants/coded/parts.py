"""Shared bits for the scenes: transforms, props, skies."""
from engine import *
ONE = np.ones((H, W), np.float32)
def many(ps):
    m = np.zeros((H, W), np.uint8); [cv2.fillPoly(m, [np.round(np.asarray(q)*16).astype(np.int32)], 255, cv2.LINE_AA, 4) for q in ps]; return m/np.float32(255)
def place(x, y, s=1., t=0., sx=1.):
    c, n = np.cos(t), np.sin(t)
    return lambda P: np.array([(x+s*(u*sx*c-v*n), y+s*(u*sx*n+v*c)) for u, v in P])
def rrect(x0, y0, x1, y1, r):
    return np.vstack([circle(x1-r, y0+r, r, a0=270, a1=360, n=8), circle(x1-r, y1-r, r, a0=0, a1=90, n=8), circle(x0+r, y1-r, r, a0=90, a1=180, n=8), circle(x0+r, y0+r, r, a0=180, a1=270, n=8)])
def solid_(a, m, c, k=.9, **kw):
    if not (isinstance(m, np.ndarray) and m.shape == (H, W)): m = poly(m)
    a.lift(m); a.wash(m, c, k, **{**dict(ragged=1, var=.55, vs=60, edge=.8), **kw}); return m
def outline(a, ps, w=1.4, c='sepia', k=1.15, closed=True, wob=.35, clip=None):
    q = a.pen(c, k); [q.line(p, w, wob, closed=closed) for p in ps]; q.flush(clip)
def stars(a, n, y1, clip=None):
    r = a.r; m = many([circle(r.uniform(0, W), r.uniform(0, y1), min(r.lognormal(-.3, .5), 3.2), n=10) for _ in range(n)])
    if clip is not None: m = m*clip
    a.gouache(np.clip(blur(m, 3)*1.4, 0, 1), hexc('#cfd8ff'), .45); a.gouache(m, hexc('#fff6dc'), .95)
def night(a, y=900):
    n1 = noise(260, a.nxt(), 6); g = smooth(y+60, y-160, YY)
    a.wash(ONE, 'slate', .8, ragged=0, edge=0, blooms=3, grad=g); a.wash(ONE, 'indigo', 1.1, ragged=0, edge=0, blooms=4, grad=g*(1+.35*n1)); a.wash(ONE, 'night', .8, ragged=0, edge=0, grad=g*np.clip(.8+n1*.6, 0, 1.4)*smooth(y, 0, YY))
def glow(a, x, y, s, c='amber', k=.8): a.gouache(np.exp(-((XX-x)**2+(YY-y)**2)/(2*s*s)), col(c), k)
def rose_(a, cx, cy, R, c='sepia', k=1.):
    q = a.pen(c, k)
    for i in range(16):
        t = i*np.pi/8; L = R if i % 4 == 0 else R*.62 if i % 2 == 0 else R*.4; p = lambda rr, an: (cx+rr*np.sin(an), cy-rr*np.cos(an))
        q.line([p(L, t), p(R*.15, t+.39), (cx, cy)], 1, .15); q.line([p(L, t), p(R*.15, t-.39)], 1, .15)
    q.line(circle(cx, cy, R*.7), .7, .2); q.line(circle(cx, cy, R*.76), .7, .2); q.flush()
    m = many([[(cx+R*(1 if i % 2 == 0 else .62)*np.sin(i*np.pi/4), cy-R*(1 if i % 2 == 0 else .62)*np.cos(i*np.pi/4)), (cx+R*.15*np.sin(i*np.pi/4+.39), cy-R*.15*np.cos(i*np.pi/4+.39)), (cx, cy)] for i in range(8)]); a.wash(m, c, .9, ragged=.4)
def lens(a, cx, cy, R, ang, L=230):
    """magnifying glass; returns the lens mask (already cleared to paper)"""
    d = np.array([np.cos(ang), np.sin(ang)]); s = lambda t: (cx+d[0]*t, cy+d[1]*t); n = np.array([-d[1], d[0]])
    a.wash(circle(cx+14, cy+18, R+14), 'umber', .3, ragged=3, soft=9)
    h = [np.array(s(R+34))+n*13, np.array(s(R+L))+n*19, np.array(s(R+L+12))+n*8, np.array(s(R+L+12))-n*8, np.array(s(R+L))-n*19, np.array(s(R+34))-n*13]
    solid_(a, h, 'rust', 1.1); a.wash(np.array([h[0], h[1], h[1]-n*13, h[0]-n*9]), 'umber', .7, ragged=1, soft=3); outline(a, [h], 1.8)
    f = [np.array(s(R+8))+n*9, np.array(s(R+40))+n*11, np.array(s(R+40))-n*11, np.array(s(R+8))-n*9]; solid_(a, f, 'ochre', 1.); outline(a, [f], 1.5)
    ring = poly(circle(cx, cy, R+15, n=160)); a.lift(ring); a.wash(ring*(1-poly(circle(cx, cy, R, n=160))), 'ochre', 1.1, ragged=.5, edge=1); outline(a, [circle(cx, cy, R+15, n=160), circle(cx, cy, R, n=160)], 1.8)
    return poly(circle(cx, cy, R-1, n=160))
def blades(a, x, y, n, h, spread, c='moss', w=8):
    ps = []; q = a.pen(a=1.); r = a.r
    for i in range(n):
        t = (i/(max(n-1, 1))-.5)*2; tip = (x+t*spread+r.normal(0, 6), y-h*(1-.45*t*t)*r.uniform(.85, 1.1)); mid = (x+t*spread*.28, y-h*.62)
        c0 = spline([(x+t*7, y), mid, tip], 16); k = np.linspace(1, .05, len(c0))*w/2; d = np.gradient(c0, axis=0); nn = np.c_[-d[:, 1], d[:, 0]]/np.hypot(*d.T)[:, None]
        ps.append(np.vstack([c0+nn*k[:, None], (c0-nn*k[:, None])[::-1]])); q.line(ps[-1], .8, .2, closed=True)
    m = many(ps); a.lift(m); a.wash(m, c, .95, ragged=.6, var=.7, vs=40); q.flush()
def cloudsky(a, top='slate', low='amber', hz=600, k=.8):
    n = noise(240, a.nxt(), 5); c = smooth(-.15, .55, n)
    a.wash(ONE, top, k, ragged=0, edge=0, grad=(1-c*.85)*smooth(hz, 0, YY), blooms=4); a.wash(ONE, low, .6, ragged=0, edge=0, grad=np.exp(-((YY-hz)/110)**2))
