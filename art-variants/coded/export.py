"""PNG -> webp covers. The paper colour is divided out so the page background shows through (mix-blend-mode: multiply)."""
import glob, os, numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
D='../../src/content/blog/covers'; os.makedirs(D,exist_ok=True); P=np.array([0xf5,0xe8,0xd5],np.float32)
def f(p):
    x=np.asarray(Image.open(p).convert('RGB'),np.float32)/P; o=f"{D}/{os.path.basename(p)[:-4]}.webp"
    Image.fromarray((np.clip(x,0,1)*255+.5).astype(np.uint8)).save(o,quality=86,method=6); return os.path.getsize(o)
with ThreadPoolExecutor(6) as e: s=list(e.map(f,sorted(glob.glob('out/*.png'))))
print(len(s),'covers',sum(s)//1024,'KB total, max',max(s)//1024,'KB')
