"""Write a comparison's charts, data files, table and product pages from one list of facts, so they cannot disagree.
Import it from a short script kept in your scratch folder: frontier() and bars() write the two charts, write_csv() and package() the data,
product() a product's page, one() its section, table() the table, items() the items.csv row; words() counts the top of the page."""
import json,re,csv,io,os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','..'))
A=ROOT+'/skills/product-comparison/assets/'
W='max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))'
js=lambda o:json.dumps(o,ensure_ascii=False)
def iframe(url,h): return '<Iframe data={{ url: "%s" }} style={{ width: "%s", maxWidth: "none", height: "%s", border: "1px solid #dde1e4", borderRadius: "10px" }} />'%(url,W,h)
FR='max(550px, min(614px, (1250px - 100vw) * 999))'
def frontier(folder,heading,xTitle,yTitle,source,points,xMax,xStep=10,yMin=0,yMax=110,yStep=20,score='v => Math.round(v) + " out of 100"',money='v => v ? "$" + Math.round(v) : "Free"',sub="Higher is better, further left is cheaper.",yUnit=""):
    cfg='const CONFIG = {\n  heading: %s,\n  sub: %s,\n  xTitle: %s, yTitle: %s,\n  xMax: %s, yUnit: %s, yMin: %s, yMax: %s, xStep: %s, yStep: %s,\n  money: %s, score: %s,\n  groups: %s,\n  source: %s,\n  line: false,\n  points: [\n    %s\n  ]\n};'%(js(heading),js(sub),js(xTitle),js(yTitle),xMax,js(yUnit),yMin,yMax,xStep,yStep,money,score,js({k:v for k,v in (("b","Free"),("a","Paid")) if any(p["group"]==k for p in points)}),js(source),",\n    ".join(js(p) for p in points))
    put(folder,'frontier.html','price-vs-quality.html',cfg,heading)
def bars(folder,heading,sub,scoreHead,priceHead,source,items,mx=100,score='v => Math.round(v)',money='v => v ? "$" + Math.round(v) : "Free"',nameHead="Plan"):
    cfg='const CONFIG = {\n  heading: %s,\n  sub: %s,\n  scoreHead: %s, priceHead: %s,\n  max: %s, score: %s, money: %s,\n  keys: { free: "Free", paid: "Paid", unsure: "Price not confirmed" },\n  source: %s,\n  items: [\n    %s\n  ]\n};'%(js(heading),js(sub),js(scoreHead),js(priceHead),mx,score,money,js(source),",\n    ".join(js(p) for p in items))
    put(folder,'ranked.html','scores-and-prices.html',cfg,heading,lambda b:b.replace('"App"',js(nameHead)).replace('>App<','>%s<'%nameHead))
def put(folder,asset,out,cfg,title,f=lambda b:b):
    h=open(A+asset).read();h=re.sub(r'const CONFIG = \{.*?\n\};',lambda m:cfg,h,count=1,flags=re.S);h=re.sub(r'<title>.*?</title>',lambda m:'<title>%s</title>'%title,h)
    open(f'{ROOT}/{folder}/{out}','w').write(f(h))
def write_csv(folder,name,head,rows):
    with open(f'{ROOT}/{folder}/data/{name}.csv','w',newline='') as f: w=csv.writer(f,lineterminator='\n');w.writerow(head);w.writerows(rows)
def package(folder,title,desc,fields,key,date,name='scores'):
    json.dump({"name":folder,"title":title,"description":desc,"created":date,"homepage":"https://datahub.io/compare/"+folder,"licenses":[{"name":"CC0-1.0","path":"https://creativecommons.org/publicdomain/zero/1.0/"}],"resources":[{"name":name,"path":name+".csv","format":"csv","mediatype":"text/csv","encoding":"utf-8","schema":{"fields":[{k:v for k,v in (("name",a),("type",b),("description",c)) if v} for a,b,c in fields],"primaryKey":key}}]},open(f'{ROOT}/{folder}/data/datapackage.json','w'),indent=2,ensure_ascii=False)
q=lambda s:'"'+str(s).replace('"','\\"')+'"'
def product(folder,slug,month,date,fm,app,intro,rows,links,good,bad,how,compare,pricenote):
    """fm: ordered dict of frontmatter; rows: [(label,value)]"""
    y="---\n"+"".join(f"{k}: {v if isinstance(v,(int,float)) else ('' if v=='' else v if v in('true','false') or k in('date','website','score_source') else q(v))}\n" for k,v in fm.items())+f"screenshot: assets/screens/{slug}.jpg\n---\n"
    t=y+f"\n{intro}\n\n![{app}'s website, {month}](assets/screens/{slug}.jpg)\n\n| | {app} |\n|---|---|\n"+"\n".join(f"| **{a}** | {c} |" for a,c in rows)
    t+="\n\n"+" · ".join(f"[{a}]({u})" for a,u in links)+"\n\n## Good for\n\n"+"\n".join("- "+x for x in good)+"\n\n## Watch out for\n\n"+"\n".join("- "+x for x in bad)+f"\n\n## How it scored\n\n{how}\n\nCompare it with the others: [{compare}](https://datahub.io/compare/{folder}). {pricenote}\n"
    open(f'{ROOT}/{folder}/{slug}.md','w').write(re.sub(r': \n',':\n',t))
def one(slug,h,app,intro,watch,month,more): return f"### {h}\n\n[![{app}'s website, {month}](assets/screens/{slug}.jpg)]({slug}.md)\n\n{intro} **Watch out:** {watch}\n\n[More on {app}: {more}]({slug}.md)\n\n"
def table(head,rows): return '<div style={{ overflowX: "auto", maxWidth: "calc(100vw - 40px)" }}>\n\n| '+" | ".join(head)+" |\n|"+"---|"*len(head)+"\n"+"\n".join("| "+" | ".join(r)+" |" for r in rows)+"\n\n</div>"
def link(name,slug): return f'<span style={{{{ whiteSpace: "nowrap" }}}}>[{name}]({slug}.md)</span>'
def items(folder):
    md=open(f'{ROOT}/{folder}/README.md').read();t=re.search(r'title: "(.*)"',md)[1];d=re.search(r'description: "(.*)"',md)[1]
    s=open(ROOT+'/items.csv').read().split('\n')
    for i,l in enumerate(s):
        if l.startswith(folder+','): s[i]=f'{folder},"{t}","{d}"'
    open(ROOT+'/items.csv','w').write('\n'.join(s))
def words(folder):
    md=open(f'{ROOT}/{folder}/README.md').read().split('---',2)[2].split('one by one')[0];return len(re.sub(r'<[^>]+/?>',' ',re.sub(r'\]\([^)]*\)',']',md)).split())
