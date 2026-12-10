"""CI-only fixture: build all 25 draft routes in an ephemeral checkout.
Never commit the fixture snapshot or deploy this build."""
import pathlib,json,re,sys,html,urllib.parse
import yaml,markdown
ROOT=pathlib.Path(__file__).resolve().parents[1]
D=ROOT/"editorial/archives/2026-12-10-25-story-sprint"
SNAP=ROOT/"src/data/wp-snapshot.json"
OUT=ROOT/"build/sprint-route-qa"
OUT.mkdir(parents=True,exist_ok=True)
manifest=json.loads((D/"manifest.json").read_text())
rows=manifest["slots"]
assert [r["number"] for r in rows]==list(range(1,26)), "Incomplete manifest"
def slug(r):
    return re.sub(r"^\d+-","",pathlib.Path(r["path"]).stem.removesuffix("-DRAFT"))
def route(r):
    return "2026/12/10/"+slug(r)+"/"
def prepare():
    snapshot=json.loads(SNAP.read_text())
    original=len(snapshot["posts"]); ids={p["id"] for p in snapshot["posts"]}
    slugs={p["slug"] for p in snapshot["posts"]}
    names={1:"Bitcoin Mining",4:"ASICs and Mining Hardware",6:"Artificial Intelligence",9:"Networking and Fiber",10:"Linux Windows and Software",11:"Programming",12:"Cybersecurity",13:"Robotics and Automation",14:"Energy and Power",15:"Renewable Energy",16:"Electrical Engineering",17:"Mechanical and Industrial Engineering",18:"Consumer Technology",20:"Gaming",21:"Automotive and EV",22:"Space and Science",25:"Sports Technology",28:"Autonomous Driving",31:"Quantum Computing"}
    for r in rows:
        raw=(ROOT/r["path"]).read_text()
        _,header,body=raw.split("---",2)
        f=yaml.safe_load(header)
        assert f["status"]=="draft",r["number"]
        s=slug(r);ident=90000000+r["number"];catid=91000000+int(f["category_id"])
        assert ident not in ids and s not in slugs
        catname=names.get(int(f["category_id"]),f"Editorial category {f['category_id']}")
        term={"id":catid,"name":catname,"slug":"qa-"+re.sub(r"[^a-z0-9]+","-",catname.lower()).strip("-"),"taxonomy":"category"}
        if not any(c["id"]==catid for c in snapshot["categories"]):
            snapshot["categories"].append({**term,"description":"Isolated draft QA category","count":0})
        next(c for c in snapshot["categories"] if c["id"]==catid)["count"]+=1
        rendered=markdown.markdown(body.strip(),extensions=["extra","sane_lists"])
        links=set(re.findall(r'https://bitcoinversus\.tech/\d{4}/\d{2}/\d{2}/[^)\s"]+',body))
        assert len(links)>=4,(s,len(links))
        snapshot["posts"].append({"id":ident,"date":"2026-12-10T12:00:00","modified":"2026-12-10T12:00:00","slug":s,"link":"https://bitcoinversus.tech/"+route(r),"title":{"rendered":html.escape(f["title"])},"excerpt":{"rendered":html.escape(f["seo_description"])},"content":{"rendered":rendered},"categories":[catid],"featured_media":0,"_embedded":{"wp:term":[[term]]}})
        ids.add(ident);slugs.add(s)
    SNAP.write_text(json.dumps(snapshot,ensure_ascii=False))
    print(f"Isolated snapshot: {original} existing + {len(rows)} draft fixtures; no production writes")
def verify():
    results=[]
    for r in rows:
        p=ROOT/"dist"/route(r)/"index.html"
        raw=p.read_text() if p.exists() else ""
        original=(ROOT/r["path"]).read_text()
        links=set(re.findall(r'https://bitcoinversus\.tech/\d{4}/\d{2}/\d{2}/[^)\s"]+',original))
        missing=[u for u in links if u not in raw]
        passed=bool(raw and not missing and "<h1" in raw and "<h2" in raw)
        results.append({"story":r["number"],"route":"/"+route(r),"html_present":bool(raw),"missing_links":missing,"passed":passed})
    report={"scope":"ephemeral draft fixture, not live or deployment output","routes_passed":sum(r["passed"] for r in results),"routes":results}
    (OUT/"routes.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
    assert report["routes_passed"]==25,"Draft route QA failure"
if __name__=="__main__":
    {"prepare":prepare,"verify":verify}[sys.argv[1]]()
