from pathlib import Path
import runpy,sys
for i in sys.argv[1:] or ['01','02','03','04','05','06','07','GA']:
 runpy.run_path(str(Path(__file__).parent/f'fig{i}.py'),run_name='__main__')
