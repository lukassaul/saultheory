#!/usr/bin/env python3
"""Curate one public project link per recently pushed repository."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote, urlparse
from concurrent.futures import ThreadPoolExecutor
from html import unescape
import json, base64, os, re, sys

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"data/projects.json"
SOURCES=json.loads((ROOT/"data/project-sources.json").read_text())
API="https://api.github.com"
def api(path):
    headers={"User-Agent":"SaulTheoryProjectReader/1.0","Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"}
    if os.environ.get("GH_TOKEN"):headers["Authorization"]="Bearer "+os.environ["GH_TOKEN"]
    with urlopen(Request(API+path,headers=headers),timeout=15) as res:return json.load(res)
def valid(url):
    p=urlparse(url or "")
    return p.scheme in ("https","http") and bool(p.netloc)
def clean(text):
    return " ".join(unescape(text or "").split())
def readme_summary(repo):
    try:
        doc=api("/repos/"+repo["full_name"]+"/readme")
        text=base64.b64decode(doc.get("content","")).decode("utf-8","replace")
        for raw in text.splitlines():
            line=raw.strip()
            if not line or line.startswith(("#","!","[!","<","- ","* ","|",">","```","---")):continue
            line=re.sub(r"!\[[^]]*\]\([^)]*\)","",line)
            line=re.sub(r"\[([^]]+)\]\([^)]*\)",r"\1",line)
            line=clean(line.replace("**","").replace("`",""))
            if len(line)>35:return line[:180]+("…" if len(line)>180 else "")
    except Exception:pass
    return ""
def verified_site(url):
    try:
        # Metadata is authoritative for candidate selection; verify public
        # availability and use the redirected custom domain when present.
        req=Request(url,headers={"User-Agent":"Mozilla/5.0 (compatible; SaulTheoryProjectReader/1.0)"})
        with urlopen(req,timeout=10) as res:
            return res.geturl() if 200<=res.status<400 and valid(res.geturl()) else None
    except Exception:return None
def project(repo):
    desc=clean(repo.get("description")) or readme_summary(repo)
    if len(desc)>180:desc=desc[:177].rsplit(" ",1)[0]+"…"
    homepage=clean(repo.get("homepage"))
    if homepage and not urlparse(homepage).scheme:homepage="https://"+homepage
    url=None
    if valid(homepage) and not repo.get("fork"):url=verified_site(homepage)
    if not url and repo.get("has_pages"):
        owner=repo["owner"]["login"]
        name=repo["name"]
        candidate=f"https://{owner.lower()}.github.io/" + ("" if name.lower()==owner.lower()+".github.io" else quote(name)+"/")
        url=verified_site(candidate)
    if not url:url=repo["html_url"]+"#readme"
    return {"name":repo["name"],"description":desc,"url":url,"repository":repo["html_url"],"pushed_at":repo["pushed_at"]}
def collect(config):
    owner=config["owner"];kind="orgs" if config["type"]=="org" else "users"
    repos=api(f"/{kind}/{quote(owner)}/repos?type=public&sort=pushed&direction=desc&per_page=50")
    if not isinstance(repos,list):raise ValueError("Invalid repository response")
    public=[r for r in repos if r.get("private") is False and r.get("visibility","public")=="public" and not r.get("archived") and not r.get("disabled") and r["name"] not in config.get("exclude",[])]
    public.sort(key=lambda r:r.get("pushed_at") or "",reverse=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        return list(pool.map(project,public[:config.get("limit",5)]))
def main():
    old=json.loads(OUT.read_text()) if OUT.exists() else []
    previous={g["owner"]:g for g in old}
    def update(config):
        group={"heading":config["heading"],"owner":config["owner"],"projects":[]}
        try:
            group["projects"]=collect(config)
            print(config["heading"]+": "+str(len(group["projects"]))+" public repositories")
        except Exception as exc:
            print(f"WARNING: {config['heading']}: {exc}; preserving previous snapshot",file=sys.stderr)
            group["projects"]=previous.get(group["owner"],{}).get("projects",[])
        return group
    with ThreadPoolExecutor(max_workers=3) as pool:groups=list(pool.map(update,SOURCES))
    OUT.write_text(json.dumps(groups,ensure_ascii=False,indent=2)+"\n")
if __name__=="__main__":main()
