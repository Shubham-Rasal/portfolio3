import sys, importlib, time
from concurrent.futures import ProcessPoolExecutor
N={i+1:n for i,n in enumerate("""defining-the-hairy-problem region-beta-paradox-coding the-final-objective-function on-reasoning byoa-bring-your-own-agent memetic-desire understanding-will-of-universe tigerbeetle-oltp-design devlog-evo2-rlvr working-hard
agentic-browser ai-manga-translator blog-1 cody-background-coding-agent database-choice-for-toy-blockchain devlog-1 devlog-2 devlog-3 devlog-4 devlog-5
devlog-6 guide-to-engineering-colleges inside-cursor-agent-traces khoj-progress-update mit-hackathon-experience notes-on-rl-questions parameter-golf programming-is-doomed sam-31-mlx web3compass-byos-experience making-sam-fast stop-fixing-the-codebase-fix-the-agent page-table-fine-tuning""".split())}
def go(i):
    t=time.time()
    try: getattr(importlib.import_module('scenes_'+'abcde'[0 if i<6 else 1 if i<11 else 2 if i<21 else 3 if i<31 else 4]),f's{i:02d}')().save(f'out/{N[i]}.png'); return f'{N[i]} {time.time()-t:.1f}s'
    except Exception: import traceback; return f'{N[i]} FAILED\n'+traceback.format_exc()[-900:]
if __name__=='__main__':
    with ProcessPoolExecutor(7) as ex: print(*ex.map(go,[int(x) for x in sys.argv[1:]] or N),sep='\n')
