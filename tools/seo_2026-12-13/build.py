import json,re,sys
sys.path.insert(0,'.')
from titles import T, EXTRA_BODY
d={x['id']:x for x in json.load(open('../meta_backup.json'))}
TT={"2ud76PFqhJA","BSUiijMGy7w","jZ6pm6n0Lh0","kFVO36mBkDI","uuUtWPrRbiU"}
PL_EX="https://www.youtube.com/playlist?list=PLM9782FyPzxw"
PL_TT="https://www.youtube.com/playlist?list=PLLixvGopgLnE"
SUB="https://www.youtube.com/@mianusman5623?sub_confirmation=1"
EMO=re.compile("[\U0001F300-\U0001FAFF☀-➿⬀-⯿️‍]")
def dur(s):
    m=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',s); h,mi,se=[int(x or 0) for x in m.groups()]; return h*3600+mi*60+se
EMOJI_FOR={"X":"📊","W":"📝","P":"💻","O":"💻"}
def clean_old_title(t,g):
    t=t.replace("**","").replace("Title:","").strip(" *#")
    t=re.sub(r"\s*\|\s*Excel ?Nova\s*$","",t,flags=re.I).strip()
    t=re.sub(r"\s*#Shorts","",t,flags=re.I).strip()
    if not EMO.search(t):
        parts=t.split(" | ",1)
        t=parts[0]+" "+EMOJI_FOR[g]+(" | "+parts[1] if len(parts)>1 else "")
    return t
JUNK_START=("title:","youtube title:","youtube description:","description:","thumbnail text:","hashtags:","📌 save this pin","📌 keywords:","keywords:","instagram")
def clean_body(desc,oldtitle):
    lines=desc.replace("\r","").split("\n"); out=[]; skip_next=False
    ot=re.sub(r"[^a-z0-9]","",oldtitle.lower())
    for ln in lines:
        s=ln.replace("**","").replace("### ","").strip()
        s=re.sub(r"^#\s+","",s)
        low=s.lower()
        if skip_next and s: skip_next=False; continue
        if low.startswith(("thumbnail text:","youtube title:","📌 keywords:","keywords:")) and len(low)<20: skip_next=True; continue
        m=re.match(r"(?i)^(youtube description|description)\s*:\s*(.+)$",s)
        if m: s=m.group(2).strip(); low=s.lower()
        elif low.startswith(JUNK_START): continue
        if s and re.sub(r"[^a-z0-9]","",low)==ot: continue
        if s.startswith("#") and len(re.findall(r"#\w+",s))>=2: continue
        if re.search(r"subscribe|like\s*\||like,|like the video|like this video|share this video|turn on notif|follow \*?\*?excel",low): continue
        if low in ("comment below","💬 comment below","💬 comment your questions","💬 comment if you have any questions.") : continue
        if s.startswith("💬"): continue
        if re.search(r"(?i)^#*\s*\S*\s*(youtube tags|tags:?$|keywords:?$)",s) and len(s)<30: skip_next=True; continue
        if re.search(r"(?i)hashtags|youtube description|youtube title",s) and len(s)<30: continue
        if s.count(",")>=6 and not re.search(r"[.!?]$",s) and "✅" not in s: continue
        if s.startswith("* "): s="• "+s[2:]
        if re.search(r"(?i)^(🎯 ?title:|📌 ?description:|🏷️ ?hashtags|social media caption|my recommendation|💡 tip: display|📌 more us$|title:$|hashtags:?$)",s): continue
        s=re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])",r"\1",s)
        out.append(s.replace("`",""))
    txt="\n".join(out)
    txt=re.sub(r"\n{3,}","\n\n",txt).strip()
    return txt.replace("<","‹").replace(">","›")
def hashtags(g,tags,short):
    base={"X":["#excel","#exceltips","#microsoftexcel"],"W":["#msword","#wordtips","#microsoftword"],"P":["#computertips","#shortcutkeys","#pctips"],"O":["#msoffice","#excel","#msword"]}[g]
    topic="#"+re.sub(r"[^a-z0-9]","",tags[0])
    h=base[:2]+([topic] if topic not in base else [])+base[2:]
    if short: h=h[:3]+["#shorts"]+h[3:]
    return " ".join(dict.fromkeys(h+["#excelnova"]))
BASE_TAGS={"X":["excel","microsoft excel","excel tips","excel tricks","excel tutorial","excel for beginners"],
 "W":["microsoft word","ms word","word tips","word tutorial","ms word for beginners"],
 "P":["computer tips","computer basics","keyboard shortcuts","pc tips","windows tips"],
 "O":["microsoft office","ms office","excel","ms word","office tips"]}
res=[]
for vid,(nt,g,tt) in T.items():
    o=d[vid]; short=dur(o['duration'])<=180
    title=nt or clean_old_title(o['title'],g)
    assert len(title)<=100,(vid,len(title))
    body=EXTRA_BODY.get(vid) or clean_body(o['description'],o['title'])
    body=body.replace("Learn 20 useful Microsoft Excel keyboard shortcuts","Learn 10 useful Microsoft Excel keyboard shortcuts") if vid=="FK4azoMb-bg" else body
    if len(body)<60: print("SHORT BODY",vid,repr(body))
    plain=re.sub(r"\s*(\|\s*)?(?:[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2194\u2795\u2300-\u23FF\uFE0F\u200d]+\s*)+(\|\s*)?"," – ",title).replace(" | "," – ").strip(" –")
    first=plain if plain[-1:] in "!?." else f"{plain}."
    pl = PL_TT if vid in TT else PL_EX
    plname = "Tricks and Tips" if vid in TT else "Excel, Word & PowerPoint Tips"
    desc=f"{first}\n\n{body}\n\n▶ More {plname}: {pl}\n🔔 Subscribe to ExcelNova for daily Excel, Office & PC tips: {SUB}\n💬 Which tip helped you most? Tell me in the comments!\n\n{hashtags(g,tt,short)}"
    if vid=="3Xg1HZ0e5Z4": desc+="\n\nInstagram: https://instagram.com/mian_usman_saqi"
    desc=desc.replace("<","‹").replace(">","›")
    tags=list(dict.fromkeys(tt+BASE_TAGS[g]+["excelnova"]+(["shorts"] if short else [])))
    while sum(len(t)+3 for t in tags)>480: tags.pop(-2)
    assert len(desc.encode())<5000
    snip={"title":title,"description":desc,"tags":tags,"categoryId":"27","defaultLanguage":"en","defaultAudioLanguage":"en"}
    res.append({"id":vid,"snippet":snip})
assert len(res)==105, len(res)
json.dump(res,open("new_meta.json","w"),ensure_ascii=False,indent=1)
titles=[r['snippet']['title'] for r in res]
dups=[t for t in set(titles) if titles.count(t)>1]
print("dups:",dups)
for r in res[:105]: print(r['id'],"|",r['snippet']['title'])
