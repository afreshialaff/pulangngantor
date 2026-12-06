import json, random, pretty_midi as pm
lay=json.load(open('/tmp/w/layout.json'))
random.seed(11)
T_END=lay['body_end']+1.0
BPM=72; BEAT=60/BPM; BAR=4*BEAT
mood={}
M=dict(
 royal=['S01','S02','S27','S35','S48'],
 intrik=['S03','S04','S13','S14','S21','S22'],
 sedih=['S08','S24','S45'],
 tenang=['S05','S06','S07','S09','S10','S11','S12','S20','S26','S34','S25'],
 misteri=['S15','S16','S17','S18','S19'],
 jatayu=['S23'],
 sekutu=['S28','S29','S30','S31'],
 laut=['S32','S33'],
 api=['S36'],
 perang=['S37','S38','S39','S40','S41','S42'],
 puncak=['S43'],
 sakral=['S44','S46'],
 gamelan=['S47'])
for k,v in M.items():
    for s in v: mood[s]=k
starts=[(d['S'],d['id']) for d in lay['scenes']]
def mood_at(t):
    cur='royal'
    for s,i in starts:
        if s<=t+0.4: cur=mood[i]
    return cur
mid=pm.PrettyMIDI(initial_tempo=BPM)
def inst(prog,vol,pan=64,drum=False):
    i=pm.Instrument(program=prog,is_drum=drum)
    i.control_changes+=[pm.ControlChange(7,vol,0),pm.ControlChange(10,pan,0),pm.ControlChange(91,85,0),pm.ControlChange(93,30,0)]
    mid.instruments.append(i);return i
pad=inst(89,70); strg=inst(48,64,50); trem=inst(44,56,78); cello=inst(42,70,40); bass=inst(43,62)
harp=inst(46,78,58); flute=inst(73,86,66); shan=inst(111,60,60); sitar=inst(104,70,44)
pizz=inst(45,72,52); cel=inst(8,60,80); vib=inst(11,68,56); glk=inst(9,48,76); mar=inst(12,64,48)
timp=inst(47,86); taiko=inst(116,104,64); brass=inst(61,62,56); horn=inst(60,66,60); choir=inst(52,68,64)
bells=inst(14,52,70); oboe=inst(68,66,70)
def n(i,p,t,d,v=70):
    if t>=T_END: return
    i.notes.append(pm.Note(max(1,min(127,int(v+random.randint(-5,5)))),p,t,min(t+d,T_END)))
# D minor / dorian material
CH={ 'Dm':[50,53,57],'Bb':[46,50,53],'Gm':[43,46,50],'C':[48,52,55],'F':[53,57,60],'A':[45,49,52],'Am':[45,48,52],'Eb':[51,55,58],'Gd':[43,47,50]}
ROOT={'Dm':38,'Bb':34,'Gm':31,'C':36,'F':41,'A':33,'Am':33,'Eb':39,'Gd':31}
PENT=[62,65,67,69,72,74,77,79] # D F G A C D F G
SLEN=[62,64,67,69,71,74,76,79] # D E G A B D E G
PROG={
 'royal':['Dm','Bb','F','C'],'intrik':['Dm','Dm','Eb','Dm'],'sedih':['Dm','Gm','Bb','A'],
 'tenang':['Dm','C','Bb','F'],'misteri':['Dm','Gm','Dm','A'],'jatayu':['Dm','Bb','Gm','A'],
 'sekutu':['Dm','F','C','Dm'],'laut':['Bb','C','Dm','Dm'],'api':['Dm','Eb','Dm','A'],
 'perang':['Dm','Bb','C','Dm'],'puncak':['Bb','C','Dm','Dm'],'sakral':['F','C','Dm','Bb'],'gamelan':['Dm','Gd','C','Dm']}
def melody(i,pool,t,steps,vel,dur_scale=1.0,prob=0.75):
    idx=random.randrange(len(pool)//2,len(pool)-2)
    tt=t
    for _ in range(steps):
        if random.random()<prob:
            idx=max(0,min(len(pool)-1,idx+random.choice([-2,-1,-1,0,1,1,2])))
            d=random.choice([1,1,1.5,2,3])*BEAT*dur_scale
            n(i,pool[idx],tt,d*0.95,vel)
            tt+=d
        else: tt+=BEAT
        if tt>=t+BAR-0.01: break
b=0;t=0.0
while t<T_END:
    m=mood_at(t+BAR/2); prog=PROG[m]; ch=prog[b%4]; notes=CH[ch]; root=ROOT[ch]
    fade=1.0
    # sustained base layer
    if m in('royal','tenang','sedih','sakral','laut','sekutu'):
        for p in notes: n(pad,p+12 if m!='sedih' else p,t,BAR+0.4,46)
    n(cello,root,t,BAR+0.3,58); n(bass,root+0 if root>=36 else root+12,t,BAR,50)
    if m=='royal':
        for k in range(8): n(harp,notes[k%3]+12+(12 if k%3==2 else 0),t+k*BEAT/2,BEAT*1.5,58)
        if b%2==0: melody(flute,PENT,t,4,70)
        else: n(bells,PENT[4],t,BEAT*3,50)
        for p in notes: n(strg,p+12,t,BAR,48)
    elif m=='tenang':
        for k in range(8): n(harp,notes[k%3]+12+(12 if k%3==2 else 0),t+k*BEAT/2,BEAT,52)
        melody(flute,PENT,t,4,64,1.2,0.6)
        if b%4==0: n(mar,PENT[3],t+BEAT,BEAT,44)
    elif m=='sedih':
        for p in notes: n(strg,p+12,t,BAR+0.2,58)
        if b%2==0: melody(oboe,PENT,t,3,66,2.0,0.8)
        n(timp,root+12,t,BEAT*2,40) if b%4==0 else None
    elif m=='intrik':
        n(cello,root+12,t+BEAT*2,BEAT*2,50)
        for p in notes: n(trem,p+12,t,BAR,50)
        if b%2==0: n(timp,38,t,BEAT*1.5,62)
        if b%4==2: n(bells,74,t+BEAT*0.5,BEAT*3,40)
    elif m=='misteri':
        for k in range(8): n(pizz,notes[k%3]+12,t+k*BEAT/2,BEAT/2,60)
        if b%2==1: n(cel,PENT[5+(b%3)],t+BEAT,BEAT*2,56)
        for p in notes: n(trem,p,t,BAR,42)
        if b%4==3: n(timp,38,t+BEAT*2,BEAT,70); n(timp,38,t+BEAT*3,BEAT,74)
    elif m=='jatayu':
        for p in notes: n(strg,p+12,t,BAR,64)
        n(horn,notes[0]+12,t,BAR,64); n(timp,38,t,BEAT,80); n(taiko,38,t+BEAT*2,BEAT,70)
        if b%2==0: melody(flute,PENT,t,4,76)
    elif m=='sekutu':
        for k in range(8): n(taiko if k%4==0 else timp,38 if k%2==0 else 45,t+k*BEAT/2,BEAT/2,72 if k%4==0 else 52)
        for p in notes: n(strg,p+12,t,BAR,56)
        melody(shan,PENT,t,4,64)
        if b%4==0: n(horn,notes[0]+12,t,BAR,60)
    elif m=='laut':
        for k in range(4): n(taiko,38,t+k*BEAT,BEAT,84-4*(k%2)*4)
        for k in range(8): n(strg,notes[k%3]+12+(12 if k%3==2 else 0),t+k*BEAT/2,BEAT/2,62)
        for p in notes: n(brass,p,t,BAR,56)
        if b%2==0: n(bells,74,t,BEAT*3,50)
    elif m=='api':
        for k in range(8): n(taiko,38 if k%2==0 else 45,t+k*BEAT/2,BEAT/2,96 if k%2==0 else 66)
        for p in notes: n(brass,p,t,BAR,70)
        for k in range(8): n(strg,notes[k%3]+12,t+k*BEAT/2,BEAT/2,70)
    elif m=='perang':
        for k in range(4): n(taiko,38,t+k*BEAT,BEAT*0.9,92 if k%2==0 else 72)
        n(timp,45,t+BEAT*1.5,BEAT,70)
        for p in notes: n(brass,p,t,BAR,60)
        for k in range(8): n(strg,notes[k%3]+(12 if b%2 else 0),t+k*BEAT/2,BEAT/2,64)
        if b%2==0: n(horn,notes[0]+12,t,BEAT*3,70)
        if b%4==3: n(bells,74,t,BEAT*3,46)
    elif m=='puncak':
        for k in range(8): n(taiko,38 if k%2==0 else 45,t+k*BEAT/2,BEAT/2,104 if k%2==0 else 80)
        for p in notes: n(brass,p,t,BAR,76); n(choir,p+12,t,BAR,70); n(strg,p+12,t,BAR,70)
        n(horn,notes[0]+12,t,BAR,78); n(bells,86,t+BEAT*2,BEAT*2,56)
    elif m=='sakral':
        for p in notes: n(choir,p+12,t,BAR+0.3,52)
        for k in range(4): n(harp,notes[k%3]+12+(12 if k%3==2 else 0),t+k*BEAT,BEAT*3,50)
        n(bells,PENT[5],t+BEAT*1.5,BEAT*3,38)
    elif m=='gamelan':
        pool=SLEN
        for k in range(8): n(vib,pool[(k*3+b)%6],t+k*BEAT/2,BEAT/2,60)
        n(glk,pool[5+(b%2)],t+BEAT,BEAT,50); n(bells,pool[0]-12,t,BEAT*3,52); n(timp,38,t,BEAT*3,50)
        melody(mar,pool,t,4,60,1.0,0.8)
        for p in notes: n(strg,p+12,t,BAR,40)
    if m=='royal' and t>T_END-BAR*8:  # megah di penutup
        for p in notes: n(brass,p,t,BAR,50); n(choir,p+12,t,BAR,50)
        n(taiko,38,t,BEAT,80); n(bells,86,t+BEAT*2,BEAT*2,50)
    b+=1;t+=BAR
mid.write('/tmp/w/score.mid');print('bars',b,'dur',t)
