"""Transparent URL-path classification heuristics."""
from urllib.parse import urlsplit
import argparse, json
RULES=(('product',('product','products','shop','item')),('category',('category','categories','collection','collections')),('article',('blog','news','article','guide','resources')),('service',('service','services','solution','solutions')),('location',('location','locations','near-me','city')))
def classify_url(url:str)->dict:
 p=urlsplit(url); seg=[x for x in p.path.lower().strip('/').split('/') if x]; label='homepage' if not seg else 'other'
 for kind,terms in RULES:
  if any(term in part for part in seg for term in terms): label=kind; break
 return {'url':url,'host':p.netloc.lower(),'path':p.path or '/','type':label,'depth':len(seg)}
def main():
 a=argparse.ArgumentParser(description=__doc__); a.add_argument('url'); print(json.dumps(classify_url(a.parse_args().url),indent=2))
if __name__=='__main__': main()
