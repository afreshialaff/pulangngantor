import json, re, textwrap, bisect
lay=json.load(open('/tmp/w/layout.json'))
def ts(t):
    t=max(0,t); h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
def srt(t):
    t=max(0,t); h=int(t//3600); m=int(t%3600//60); s=int(t%60); ms=int(round((t-int(t))*1000))
    if ms==1000: s+=1; ms=0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
def tokens(text):
    # return list of (word, brk) brk: 2=sentence end, 1=comma-ish, 0 none
    out=[]
    for w in text.split():
        b=0
        if re.search(r'[.?!]["”)]?$',w): b=2
        elif re.search(r'[,:;—–]["”)]?$',w): b=1
        out.append((w,b))
    return out
def wrap2(text,width=42):
    lines=textwrap.wrap(text,width=width,break_long_words=False)
    if len(lines)<=2: return lines
    # balance into 2 by halves (fallback width bigger)
    return textwrap.wrap(text,width=int(len(text)/2)+8,break_long_words=False)[:2]
events=[];labels=[]
for d in lay['scenes']:
    toks=tokens(d['vo']); sp0=d['sp_start']; sp1=d['sp_end']; sp=sp1-sp0
    # cumulative char positions at end of each word
    cum=[];c=0
    for w,b in toks: c+=len(w)+1; cum.append(c)
    total=cum[-1]
    pauses=[(p-sp0,du) for p,du in d['pauses'] if sp0<p<sp1]
    brks=[k for k,(w,b) in enumerate(toks) if b>0 and k<len(toks)-1]
    anchors=[(0.0,0.0)]  # (char,time) in scene-local
    used=-1;lastt=0.0
    for k in brks:
        tgt=cum[k]/total*sp
        best=None
        for pi,(pc,du) in enumerate(pauses):
            if pi<=used or pc<=lastt+0.05: continue
            if abs(pc-tgt)<=(1.0 if toks[k][1]==2 else 0.7):
                if best is None or abs(pc-tgt)<abs(pauses[best][0]-tgt): best=pi
        if best is not None:
            used=best;lastt=pauses[best][0];anchors.append((cum[k],lastt))
    anchors.append((total,sp))
    cs=[a[0] for a in anchors];tsl=[a[1] for a in anchors]
    def warp(ch):
        ch=min(max(ch,0),total)
        j=bisect.bisect_right(cs,ch)-1; j=min(j,len(cs)-2)
        c0,c1=cs[j],cs[j+1];t0,t1=tsl[j],tsl[j+1]
        return t0+(ch-c0)/(c1-c0)*(t1-t0) if c1>c0 else t0
    # group words to events
    ev=[];cur=[];curlen=0
    def flush():
        global cur,curlen
        if cur: ev.append(cur)
        cur=[];curlen=0
    for k,(w,b) in enumerate(toks):
        cur.append(k);curlen+=len(w)+1
        if b==2: flush()
        elif b==1 and curlen>=44: flush()
    flush()
    # split any very long event at the comma nearest middle
    ev2=[]
    for e in ev:
        L=sum(len(toks[k][0])+1 for k in e)
        if L>92:
            half=L/2;c=0;bi=None;bd=1e9
            for n,k in enumerate(e[:-1]):
                c+=len(toks[k][0])+1
                dd=abs(c-half)-(8 if toks[k][1]==1 else 0)
                if dd<bd: bd=dd;bi=n
            ev2+= [e[:bi+1],e[bi+1:]]
        else: ev2.append(e)
    seg=[]
    for e in ev2:
        a=cum[e[0]]-len(toks[e[0]][0])-1; b=cum[e[-1]]
        txt=' '.join(toks[k][0] for k in e)
        seg.append([warp(a),warp(b),txt])
    for i,s in enumerate(seg):
        s[0]=max(0.0,s[0]-0.05 if i==0 else s[0])
        if i+1<len(seg): s[1]=max(s[1],seg[i+1][0]-0.04) if False else seg[i+1][0]-0.03
        else: s[1]=sp+0.2
    for s in seg:
        T0=d['vo_t']+s[0];T1=d['vo_t']+s[1]
        events.append((T0,T1,s[2],d['id']))
    if d['sec_start']:
        labels.append((d['vo_t']-0.1,d['vo_t']+3.4,d['on_screen'],d['bagian']))
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Sub,Montserrat,50,&H00FFFFFF,&H000000FF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,3.2,1.2,2,120,120,64,1
Style: Lbl,Montserrat,34,&H00D8E6F5,&H000000FF,&H00101010,&H80000000,-1,0,0,0,100,100,3,0,1,2.4,0.8,7,90,90,70,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
with open('/tmp/w/sub.ass','w',encoding='utf-8') as f:
    f.write(hdr)
    for T0,T1,txt,i in events:
        lines=wrap2(txt)
        f.write(f"Dialogue: 0,{ts(T0)},{ts(T1)},Sub,,0,0,0,,{(chr(92)+'N').join(lines)}\n")
    for T0,T1,t,b in labels:
        f.write(f"Dialogue: 1,{ts(T0)},{ts(T1)},Lbl,,0,0,0,,{{\\fad(500,700)}}{t}\n")
with open('/tmp/w/sub.srt','w',encoding='utf-8') as f:
    for n,(T0,T1,txt,i) in enumerate(events,1):
        f.write(f"{n}\n{srt(T0)} --> {srt(T1)}\n{chr(10).join(wrap2(txt))}\n\n")
json.dump(dict(events=events,labels=labels),open('/tmp/w/events.json','w'),ensure_ascii=False)
print(len(events),'events')
mx=max(len(' '.join(wrap2(e[2]))) for e in events);print('max chars',mx)
for e in events[:8]: print(round(e[0],2),round(e[1],2),e[2][:70])
