"""Summarize internal-link CSVs with source_url and target_url columns."""
import argparse,csv,json
from collections import Counter
from urllib.parse import urlsplit
def analyze_links(rows:list[dict])->dict:
 src,dst,domains=Counter(),Counter(),set()
 for row in rows:
  s=(row.get('source_url') or '').strip(); t=(row.get('target_url') or '').strip(); sh=urlsplit(s).netloc.lower(); th=urlsplit(t).netloc.lower()
  if s and t and sh and sh==th: src[s]+=1; dst[t]+=1; domains.add(sh)
 return {'internal_link_rows':sum(src.values()),'domains':sorted(domains),'most_linked_targets':[{'url':u,'inlinks':n} for u,n in dst.most_common(20)],'sources_with_most_links':[{'url':u,'outlinks':n} for u,n in src.most_common(20)],'note':'Orphan detection requires a complete page inventory as well as this link export.'}
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument('csv_file'); path=p.parse_args().csv_file
 with open(path,newline='',encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
 print(json.dumps(analyze_links(rows),indent=2))
if __name__=='__main__': main()
