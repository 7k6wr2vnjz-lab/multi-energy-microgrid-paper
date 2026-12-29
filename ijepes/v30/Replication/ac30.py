"""Apply the two archived passes to each hour, including archived checkpoints."""
import sys
from pathlib import Path
for name in ('ac26','mapped26'):
 src=Path(name+'.py').read_text()
 src=src.replace('analysis26/', 'r30/').replace("for pol in ('PELG' if not h else 'PG'):", "for pol in 'PG':")
 src=src[:src.index('for ev,h in [')]+"""for ev,h in [(19,int(vv)) for vv in sys.argv[1:]]:"""+src[src.index('\n if h:'):]
 if name=='ac26':src=src.replace('x,m=dispatch(k,ev)',"""x,m=dispatch(k,ev)
 (out/f'ratio_{pol}_{ev}_{h}.txt').write_text(str(m))""")
 import subprocess
 subprocess.run([sys.executable,'-c',src,*sys.argv[1:]],check=True)
