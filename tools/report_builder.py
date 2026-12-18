"""Generate a Markdown report from structured, evidence-backed findings."""
import argparse,json
from pathlib import Path
def build_report(data:dict)->str:
 lines=[f"# {data.get('title') or 'SEO Findings Report'}",'',f"**Scope:** {data.get('scope','Not supplied')}",f"**Date:** {data.get('date','Not supplied')}",'','## Summary','',data.get('summary','No executive summary supplied.'),'','## Findings','']
 findings=data.get('findings',[])
 if not findings: lines.append('No findings were supplied.')
 for i,item in enumerate(findings,1):
  lines += [f"### {i}. {item.get('issue','Unspecified issue')}",f"- **Priority:** {item.get('priority','Not assessed')}",f"- **Impact:** {item.get('impact','Not assessed')}",f"- **Confidence:** {item.get('confidence','Not assessed')}",f"- **Evidence:** {item.get('evidence','No evidence supplied')}",f"- **Recommendation:** {item.get('recommendation','No recommendation supplied')}",'']
 lines += ['## Limitations','',data.get('limitations','Limitations were not supplied.'),'']; return '\n'.join(lines)
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument('json_file'); p.add_argument('--output',default='-'); a=p.parse_args(); report=build_report(json.loads(Path(a.json_file).read_text(encoding='utf-8')))
 if a.output=='-': print(report)
 else: Path(a.output).write_text(report,encoding='utf-8')
if __name__=='__main__': main()
