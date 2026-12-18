"""Fetch and parse XML sitemaps with conservative size and URL limits."""
from urllib.parse import urlparse
from urllib.request import Request,urlopen
from urllib.error import URLError,HTTPError
import argparse,ipaddress,json,socket,xml.etree.ElementTree as ET
MAX_BYTES,MAX_URLS,TIMEOUT=5*1024*1024,20000,10
def validate_public_url(url:str)->None:
 p=urlparse(url)
 if p.scheme not in {'http','https'} or not p.hostname: raise ValueError('Only absolute HTTP or HTTPS URLs are accepted.')
 host=p.hostname
 if host.lower()=='localhost' or host.endswith('.local'): raise ValueError('Local hostnames are not allowed.')
 try: ips={e[4][0] for e in socket.getaddrinfo(host,p.port or (443 if p.scheme=='https' else 80))}
 except socket.gaierror as exc: raise ValueError(f'Could not resolve host: {host}') from exc
 if any(not ipaddress.ip_address(ip).is_global for ip in ips): raise ValueError('Private, loopback, link-local, and reserved IPs are not allowed.')
def fetch_xml(url:str)->bytes:
 validate_public_url(url); req=Request(url,headers={'User-Agent':'BeyondSEO-SitemapReader/2.0','Accept':'application/xml,text/xml,*/*'})
 try:
  with urlopen(req,timeout=TIMEOUT) as r:
   if r.status!=200: raise ValueError(f'Unexpected HTTP status: {r.status}')
   data=r.read(MAX_BYTES+1)
 except (HTTPError,URLError,TimeoutError) as exc: raise ValueError(f'Unable to fetch sitemap: {exc}') from exc
 if len(data)>MAX_BYTES: raise ValueError(f'Sitemap exceeds {MAX_BYTES} byte limit.')
 return data
def parse_sitemap(xml_bytes:bytes,limit:int=MAX_URLS)->dict:
 root=ET.fromstring(xml_bytes); kind=root.tag.rsplit('}',1)[-1].lower()
 locs=[n.text.strip() for n in root.iter() if n.tag.rsplit('}',1)[-1].lower()=='loc' and n.text and n.text.strip()][:max(0,limit)]
 if kind=='sitemapindex': return {'type':'sitemap_index','count':len(locs),'items':locs}
 if kind=='urlset': return {'type':'urlset','count':len(locs),'urls':locs}
 raise ValueError(f'Unsupported XML root element: {kind}')
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument('url'); p.add_argument('--limit',type=int,default=MAX_URLS); a=p.parse_args()
 if not 1<=a.limit<=MAX_URLS: p.error(f'--limit must be between 1 and {MAX_URLS}')
 print(json.dumps(parse_sitemap(fetch_xml(a.url),a.limit),indent=2))
if __name__=='__main__': main()
