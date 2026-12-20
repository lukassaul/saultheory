#!/usr/bin/env python3
"""Refresh scholarly metrics and recent public GitHub push activity."""
import json, os, sys
from pathlib import Path
from datetime import datetime, timezone, timedelta
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/metrics.json"
# OpenAlex has split Lukas Saul's publications across four disambiguated
# records. These were checked against the public bibliography and affiliation.
AUTHOR_IDS = [
    "A5010095699", "A5000157684", "A5165958890", "A5012585643"
]
GITHUB = [
    ("Lukas Saul", "lukassaul", "/users/lukassaul/events/public"),
    ("Vermont Secure Computing", "Vermont-Secure-Computing", "/orgs/Vermont-Secure-Computing/events")
]
NOW = datetime.now(timezone.utc)
TODAY = NOW.date()
def read_json(base, path, params=None, github=False):
    headers={"User-Agent":"SaulTheoryMetrics/1.0","Accept":"application/json"}
    if github:
        headers.update({"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
        if os.environ.get("GH_TOKEN"):headers["Authorization"]="Bearer "+os.environ["GH_TOKEN"]
    params=dict(params or {})
    if not github and os.environ.get("OPENALEX_API_KEY"):params["api_key"]=os.environ["OPENALEX_API_KEY"]
    url=base+path+("?"+urlencode(params) if params else "")
    with urlopen(Request(url,headers=headers),timeout=25) as response:
        return json.load(response)
def author_works(author):
    cursor="*"; result=[]
    while cursor:
        data=read_json("https://api.openalex.org","/works",{
            "filter":"author.id:"+author,
            "select":"id,cited_by_count,counts_by_year",
            "per_page":200,"cursor":cursor
        })
        batch=data.get("results",[])
        if not batch:break
        result.extend(batch)
        cursor=data.get("meta",{}).get("next_cursor")
    if not result:raise ValueError("No OpenAlex works for "+author)
    return result
def research():
    with ThreadPoolExecutor(max_workers=4) as pool:
        batches=list(pool.map(author_works,AUTHOR_IDS))
    works={w["id"]:w for batch in batches for w in batch}
    counts=sorted([w.get("cited_by_count",0) or 0 for w in works.values()],reverse=True)
    years={y:0 for y in range(TODAY.year-9,TODAY.year+1)}
    for w in works.values():
        for row in w.get("counts_by_year",[]):
            if row["year"] in years:years[row["year"]]+=row.get("cited_by_count",0) or 0
    return {"source":"OpenAlex","authors":AUTHOR_IDS,"as_of":str(TODAY),"works":len(works),
            "citations":sum(counts),"h_index":sum(v>=i for i,v in enumerate(counts,1)),
            "yearly":[{"year":y,"citations":n} for y,n in years.items()]}
def events(source):
    name,owner,endpoint=source
    rows=[]
    for page in range(1,4):
        batch=read_json("https://api.github.com",endpoint,{"per_page":100,"page":page},github=True)
        if not isinstance(batch,list):raise ValueError("Unexpected event feed")
        rows.extend(batch)
        if len(batch)<100:break
    pushes={}
    for e in rows:
        repo=e.get("repo",{}).get("name","")
        if e.get("type")!="PushEvent" or e.get("public") is False or not repo.lower().startswith(owner.lower()+"/") or repo.lower()=="lukassaul/saultheory":continue
        if e.get("actor",{}).get("login","").endswith("[bot]"):continue
        pushes[e["id"]]=e["created_at"][:10]
    return name,pushes,len(rows)>=300
def github():
    with ThreadPoolExecutor(max_workers=2) as pool:feeds=list(pool.map(events,GITHUB))
    first=TODAY-timedelta(days=27)
    # Four seven-day intervals, ending today.
    bins=[{"label":(first+timedelta(days=i*7)).isoformat(),"personal":0,"vermont":0} for i in range(4)]
    totals={"personal":0,"vermont":0}
    for key,(_,pushes,_) in zip(totals,feeds):
        for day in pushes.values():
            date=datetime.fromisoformat(day).date()
            if first<=date<=TODAY:
                index=(date-first).days//7
                bins[index][key]+=1
                totals[key]+=1
    return {"source":"GitHub public event feed","as_of":str(TODAY),"days":28,
            "limited":any(f[2] for f in feeds),"bins":bins,"totals":totals}
def main():
    data=json.loads(OUT.read_text()) if OUT.exists() else {}
    for key,fn in [("research",research),("github",github)]:
        try:
            fresh=fn()
            data[key]=fresh
            print(key,json.dumps(fresh,ensure_ascii=False))
        except Exception as exc:
            print(f"WARNING: {key}: {type(exc).__name__}; retaining previous snapshot",file=sys.stderr)
    OUT.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    if not all(key in data for key in ("research","github")):raise SystemExit("Missing metrics; retry refresh")
if __name__=="__main__":main()
