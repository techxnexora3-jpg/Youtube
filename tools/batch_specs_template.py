import json, os
B="/tmp/claude-0/s/138717735210/batch4"
CTA="💬 Which one was new to you? Tell me in the comments!\n🔔 Subscribe to NEXORATECHX for daily tech tips, tricks & hacks."
def lc(s): return s[0].lower()+s[1:] if len(s)>1 and s[1].islower() else s
V=[]
exec(open('/tmp/claude-0/s/138717735210/batch4/videos.py').read())
for v in V:
    d=f"{B}/{v['slug']}"; os.makedirs(d+"/vo",exist_ok=True)
    c={k:v[k] for k in ["accent","accent2","intro","tips","lines","thumb"]}
    c["outro"]=v.get("outro",["Which one","was new to you?"])
    c.update(vo_dir=d+"/vo",work_dir=d,out=f"{d}/{v['slug']}.mp4",thumb_v_out=f"{d}/{v['slug']}_thumbnail.jpg")
    json.dump(c,open(d+"/config.json","w"),indent=1,ensure_ascii=False)
    steps="\n".join(f"{n}️⃣ {t[0]} — {t[1]} ({t[2]})" for n,t in zip(range(1,6),v["tips"]))
    v["description"]=f"{v['hook']}\n\n{steps}\n\n{CTA.replace('was new to you?',v.get('outro',['','was new to you?'])[1])}\n\n{v['hashtags']}"
json.dump([{k:v[k] for k in ["slug","title","playlist","description","tags"]} for v in V],open(f"{B}/meta.json","w"),ensure_ascii=False,indent=1)
open(f"{B}/slugs.txt","w").write("\n".join(v["slug"] for v in V)+"\n")
print(V[4]["description"])
