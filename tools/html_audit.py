"""Audit saved HTML metadata; this utility makes no network requests."""
from html.parser import HTMLParser
from pathlib import Path
import argparse,json
class Parser(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True); self.title=[]; self.h1=[]; self._h=[]; self.it=False; self.ih=False; self.description=self.canonical=self.robots=None
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='title': self.it=True
  elif tag=='meta':
   n=(a.get('name') or '').lower()
   if n=='description': self.description=(a.get('content') or '').strip()
   if n=='robots': self.robots=(a.get('content') or '').strip()
  elif tag=='link' and 'canonical' in (a.get('rel') or '').lower().split(): self.canonical=(a.get('href') or '').strip()
  elif tag=='h1': self.ih=True; self._=[]
 def handle_endtag(self,tag):
  if tag=='title': self.it=False
  elif tag=='h1' and self.ih: self.h1.append(' '.join(''.join(self._).split())); self.ih=False
 def handle_data(self,data):
  if self.it: self.title.append(data)
  if self.ih: self._.append(data)
def audit_html(html:str)->dict:
 p=Parser(); p.feed(html); title=' '.join(''.join(p.title).split()); f=[]
 if not title: f.append({'check':'title','status':'missing','evidence':'No title element found.'})
 if not p.description: f.append({'check':'meta_description','status':'missing','evidence':'No meta description found.'})
 if not p.h1: f.append({'check':'h1','status':'missing','evidence':'No H1 heading found.'})
 elif len(p.h1)>1: f.append({'check':'h1','status':'multiple','evidence':f'Found {len(p.h1)} H1 elements.'})
 if p.robots and 'noindex' in p.robots.lower(): f.append({'check':'indexability','status':'noindex','evidence':f'Robots meta content: {p.robots}'})
 return {'title':title or None,'meta_description':p.description,'canonical':p.canonical,'robots':p.robots,'h1':p.h1,'findings':f}
def main():
 a=argparse.ArgumentParser(description=__doc__); a.add_argument('html_file'); path=a.parse_args().html_file
 print(json.dumps(audit_html(Path(path).read_text(encoding='utf-8',errors='replace')),indent=2))
if __name__=='__main__': main()
