import re, json, urllib.request
SOURCES={
 "standard":"https://www.apkmirror.com/apk/niantic-inc/pokemon-go/",
 "samsung":"https://www.apkmirror.com/apk/niantic-inc/pokemon-go-samsung-galaxy-apps-version/"}
import os
out={}
prev={}
if os.path.exists("pogo-latest.json"):
    try: prev=json.load(open("pogo-latest.json"))
    except Exception: prev={}
for k,src in SOURCES.items():
    req=urllib.request.Request(src,headers={"User-Agent":"Mozilla/5.0 (Linux; Android 16) AppleWebKit/537.36 Chrome/130 Mobile Safari/537.36"})
    try:
        html=urllib.request.urlopen(req,timeout=20).read().decode("utf-8","ignore")
    except Exception:
        html=""
    versions=[];seen=set()
    for m in re.finditer(r'href="(/apk/niantic-inc/[^"]*?pokemon-go[^"]*?-(\d+)-(\d+)-(\d+)-release/)"',html):
        v=f"{m.group(2)}.{m.group(3)}.{m.group(4)}"
        if v in seen: continue
        seen.add(v); versions.append({"version":v,"page":"https://www.apkmirror.com"+m.group(1)})
        if len(versions)>=3: break
    out[k]={"challengeRequired":len(versions)==0,"versions":versions if versions else prev.get(k,{}).get("versions",[])}
json.dump(out,open("pogo-latest.json","w"),ensure_ascii=False,indent=2)
print(out)
