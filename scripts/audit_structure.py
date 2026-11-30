"""Mechanical structure and mirrors; not semantic source certification."""
from pathlib import Path
import subprocess,json,hashlib,os
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parent.parent
# External rigorous-explainer checkers; absent from the public tree, so CI skips them.
CHECKS=Path(os.environ.get('RIGOROUS_EXPLAINER_SCRIPTS',Path.home()/'.agents/skills/rigorous-explainer/scripts'))
rows=[]
for path in sorted((ROOT/'chapters').glob('*.html')):
 soup=BeautifulSoup(path.read_text(encoding='utf-8'),'html.parser'); md=path.with_suffix('.md').read_text(encoding='utf-8')
 row={'page':path.relative_to(ROOT).as_posix(),'words_including_solutions':len(soup.main.get_text(' ',strip=True).split()),'exercise_containers':len(soup.select('.exercise')),'worked_solutions':len(soup.find_all('details')),'nested_anchors':len(soup.select('a a')),'missing_md_links':[a['href'] for a in soup.main.select('a[href]') if not a.find_parent(['nav','footer']) and not a.find_parent(class_='toc') and '('+a['href']+')' not in md],'html_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'markdown_sha256':hashlib.sha256(path.with_suffix('.md').read_bytes()).hexdigest(),'checks':{}}
 for name in ['check_links.py','check_prose.py','checktex.py'] if CHECKS.is_dir() else []:
  result=subprocess.run(['python','-X','utf8',str(CHECKS/name),row['page']],capture_output=True,text=True,encoding='utf-8',cwd=ROOT);row['checks'][name]={'returncode':result.returncode,'output':result.stdout+result.stderr}
 rows.append(row)
(ROOT/'qa/full-course-static-structure.json').write_text(json.dumps(rows,indent=2),encoding='utf-8',newline='\n')
(ROOT/'qa/modules-16-18-static-structure.json').write_text(json.dumps(rows[-3:],indent=2),encoding='utf-8',newline='\n')
flags=[row for row in rows if row['nested_anchors'] or row['missing_md_links'] or any(check['returncode'] or name=='check_prose.py' and '0 advisory' not in check['output'] for name,check in row['checks'].items())]
print(json.dumps({'external_checks':'run' if CHECKS.is_dir() else 'skipped: rigorous-explainer scripts not present','modules':len(rows),'words_including_solutions':sum(row['words_including_solutions'] for row in rows),'worked_solutions':sum(row['worked_solutions'] for row in rows),'flags':flags},indent=2))
raise SystemExit(bool(flags))
