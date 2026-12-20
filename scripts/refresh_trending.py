#!/usr/bin/env python3
"""Refresh the configured links. No third-party keys, only public feeds/site."""
import json, sys, re, html
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.parse import urlparse, urljoin
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/trending.json"
SOURCES = [
  ("Phys.org", "https://phys.org/physics-news/sort/rank/1d/", "phys"),
  ("Anton Petrov", "https://www.youtube.com/feeds/videos.xml?channel_id=UCciQ8wFcVoIIMi-lfu8-cjQ", "atom"),
  ("Sabine Hossenfelder", "https://www.youtube.com/feeds/videos.xml?channel_id=UC1yNl2E66ZzKApQdRuTQ4tw", "atom"),
  ("Alexander Unzicker", "https://www.youtube.com/feeds/videos.xml?channel_id=UC2r6quRlj_KdT7QBPjB3GsA", "atom"),
  ("John Carlos Baez", "https://johncarlosbaez.wordpress.com/feed/", "rss"),
  ("Stephen Wolfram", "https://writings.stephenwolfram.com/feed/", "rss"),
]
NS = {"atom": "http://www.w3.org/2005/Atom"}
def fetch(url):
    req=Request(url,headers={"User-Agent":"Mozilla/5.0 (compatible; SaulTheoryFeedReader/1.0; +https://saultheory.com)","Accept":"application/rss+xml, application/atom+xml, text/html, */*"})
    with urlopen(req, timeout=20) as res:
        return res.read(7_000_000)
def clean(value):
    return " ".join(html.unescape(value or "").split())
def valid_url(url):
    return urlparse(url).scheme in {"http","https"} and bool(urlparse(url).netloc)
class PhysHeadlines(HTMLParser):
    """Use Phys.org's own ranked physics headlines, in page order."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchor=None;self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="a" and "news-link" in a.get("class","").split() and "/news/" in a.get("href",""):
            self.anchor=[a.get("href",""),""]
    def handle_data(self,data):
        if self.anchor is not None:self.anchor[1]+=data
    def handle_endtag(self,tag):
        if tag=="a" and self.anchor is not None:
            url,title=self.anchor;self.anchor=None
            url=urljoin("https://phys.org",url); title=clean(title)
            if title and valid_url(url):self.links.append((title,url))
def item(source, kind, body):
    if kind=="phys":
        p=PhysHeadlines();p.feed(body.decode("utf-8","replace"))
        if not p.links:raise ValueError("No ranked headlines in Phys.org page")
        title,url=p.links[0]
    elif kind=="rss":
        entry=ET.fromstring(body).find("./channel/item")
        if entry is None:raise ValueError("No RSS entry")
        title,url=clean(entry.findtext("title")),clean(entry.findtext("link"))
    else:
        entries=ET.fromstring(body).findall("atom:entry",NS)
        if not entries:raise ValueError("No public YouTube uploads")
        # Choose newest publication, not the most recently edited title.
        entry=max(entries,key=lambda x:x.findtext("atom:published","",NS))
        title=clean(entry.findtext("atom:title","",NS))
        links=entry.findall("atom:link",NS)
        url=next((x.get("href","") for x in links if x.get("rel","alternate")=="alternate"),"")
    if not title or not valid_url(url):raise ValueError("Missing or invalid title/link")
    return {"source":source,"title":title,"url":url}
def update(s):
    name,url,kind=s
    try:return (name,item(name,kind,fetch(url)),None)
    except Exception as exc:return (name,None,str(exc))
def main():
    old=json.loads(OUT.read_text()) if OUT.exists() else []
    previous={v["source"]:v for v in old}
    with ThreadPoolExecutor(max_workers=len(SOURCES)) as pool:results=list(pool.map(update,SOURCES))
    rows=[]
    for name,value,err in results:
        if value:
            rows.append(value);print(name+": "+value["title"])
        elif name in previous:
            rows.append(previous[name]);print(f"WARNING: {name}: {err}; kept the last successful link",file=sys.stderr)
        else:
            print(f"WARNING: {name}: {err}; no previous link",file=sys.stderr)
    OUT.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n")
    if len(rows)!=len(SOURCES):raise SystemExit("Waiting for all configured feeds; see warnings above.")
if __name__=="__main__":main()
