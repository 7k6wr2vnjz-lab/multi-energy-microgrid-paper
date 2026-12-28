import sys,runpy
from pathlib import Path
for s in sorted(Path(__file__).parent.glob('fig*.py')):
 print(s.name,flush=True)
 runpy.run_path(str(s))
