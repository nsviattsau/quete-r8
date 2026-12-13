import math, html
# ---------- Pont de Léonard (vue de côté), géométrie : bouts des planches SUR les traverses, milieu SOUS une traverse ----------
h=t=7.8; L=117.0; N=6; s=55.0
y=[-h/2]+[-h/2+(h+t)*k*(N-k) for k in range(1,N)]+[-h/2]   # centre des traverses, 0 et N = sol
def P(j): return y[j]+h/2+t/2   # hauteur du centre d'une planche posée sur la traverse j
S=1.55; X0=40; GY=300  # échelle px/mm, marge gauche, ligne du sol (px)
def X(x): return X0+x*S
def Y(v): return GY-v*S
def plank(k,col,lab):
    x1,y1=(k-1)*s,P(k-1); x2,y2=(k+1)*s,P(k+1)
    ang=math.atan2(y2-y1,x2-x1); cx,cy=(x1+x2)/2,(y1+y2)/2
    dx,dy=math.cos(ang)*L/2,math.sin(ang)*L/2
    ax,ay,bx,by=cx-dx,cy-dy,cx+dx,cy+dy
    nx,ny=-math.sin(ang)*t/2,math.cos(ang)*t/2
    pts=[(ax+nx,ay+ny),(bx+nx,by+ny),(bx-nx,by-ny),(ax-nx,ay-ny)]
    d=" ".join(f"{X(px):.1f},{Y(py):.1f}" for px,py in pts)
    lx,ly=X(cx-dx*0.55),Y(cy-dy*0.55)
    return f'<polygon points="{d}" fill="{col}" stroke="#5a3d1a" stroke-width="1.4"/>'+(f'<circle cx="{lx:.1f}" cy="{ly-16:.1f}" r="11" fill="#fff" stroke="#1d3a8a" stroke-width="1.5"/><text x="{lx:.1f}" y="{ly-11.5:.1f}" class="num">{lab}</text>' if lab else "")
def bar(k,lab,col="#e9c27a"):
    w=23.4
    return f'<rect x="{X(k*s-w/2):.1f}" y="{Y(y[k]+h/2):.1f}" width="{w*S:.1f}" height="{h*S:.1f}" rx="2" fill="{col}" stroke="#5a3d1a" stroke-width="1.4"/>'+(f'<circle cx="{X(k*s):.1f}" cy="{Y(y[k]+h/2)-17:.1f}" r="11" fill="#d1283a"/><text x="{X(k*s):.1f}" y="{Y(y[k]+h/2)-12.5:.1f}" class="num w">{lab}</text>' if lab else "")
order={}  # numéro de pose
n=1
order[("p",1)]=n;n+=1
for k in range(1,N):
    order[("b",k)]=n;n+=1
    if k+1<=N-1: order[("p",k+1)]=n;n+=1
# ordre réel : P1, T1, P2, T2, P3 ...  -> refaire proprement
seq=[("p",1),("b",1)]
for k in range(2,N): seq+= [("p",k),("b",k)]
order={e:i+1 for i,e in enumerate(seq)}
def bridge_svg(adult_until=0,highlight=None,labels=True,width=560):
    W=X(N*s)+40; H=GY+30
    out=[f'<svg viewBox="0 0 {W:.0f} {H:.0f}" width="{width}" xmlns="http://www.w3.org/2000/svg">',
         '<style>.num{font:700 13px "DejaVu Sans",sans-serif;text-anchor:middle;fill:#1d3a8a}.num.w{fill:#fff}</style>']
    # rivière + sol + butées
    out.append(f'<rect x="{X(1.2*s):.0f}" y="{GY:.0f}" width="{(3.6*s)*S:.0f}" height="14" fill="#9cc7ef"/>')
    out.append(f'<line x1="0" y1="{GY}" x2="{W:.0f}" y2="{GY}" stroke="#3a3a46" stroke-width="2"/>')
    for bx in (X(-L/2*0.95)-14, X(N*s+L/2*0.95)+2):
        out.append(f'<rect x="{bx:.0f}" y="{GY-34}" width="12" height="34" fill="#7d8597"/>')
    # traverses derrière, planches serrées (paires paires) derrière, écartées devant
    els=[]
    for k in range(1,N):
        els.append(("b",k))
    for k in range(2,N,2): els.insert(0,("p",k))
    for k in range(1,N,2): els.append(("p",k))
    for e in els:
        lab=order[e] if labels else None
        if e[0]=="p":
            col="#c98f4a" if e[1]%2 else "#f0d3a0"
            if highlight and e in highlight: col="#e05561"
            out.append(plank(e[1],col,lab))
        else:
            col="#e05561" if highlight and e in highlight else "#e9c27a"
            out.append(bar(e[1],lab,col))
    out.append('</svg>')
    return "".join(out)
def junction_svg():
    return '''<svg viewBox="0 0 320 150" width="250" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans" font-size="12">
<rect x="20" y="104" width="280" height="16" fill="#f0d3a0" stroke="#5a3d1a" stroke-width="1.5" transform="rotate(-6 160 112)"/>
<rect x="138" y="80" width="44" height="16" rx="2" fill="#e9c27a" stroke="#5a3d1a" stroke-width="1.5"/>
<rect x="40" y="52" width="122" height="16" fill="#c98f4a" stroke="#5a3d1a" stroke-width="1.5" transform="rotate(14 160 64)"/>
<rect x="160" y="52" width="122" height="16" fill="#c98f4a" stroke="#5a3d1a" stroke-width="1.5" transform="rotate(-14 160 64)"/>
<text x="10" y="22" fill="#1d3a8a">③ les BOUTS des planches : SUR la traverse</text>
<text x="192" y="95" fill="#d1283a">② traverse</text>
<text x="10" y="145" fill="#1d3a8a">① le MILIEU d'autres planches : SOUS la traverse</text></svg>'''
def top_svg():
    return '''<svg viewBox="0 0 300 130" width="230" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans" font-size="12">
<rect x="20" y="22" width="250" height="20" fill="#c98f4a" stroke="#5a3d1a"/><rect x="20" y="94" width="250" height="20" fill="#c98f4a" stroke="#5a3d1a"/>
<rect x="20" y="48" width="250" height="18" fill="#f0d3a0" stroke="#5a3d1a"/><rect x="20" y="70" width="250" height="18" fill="#f0d3a0" stroke="#5a3d1a"/>
<rect x="140" y="10" width="28" height="116" rx="2" fill="#e9c27a" stroke="#5a3d1a" opacity=".9"/>
<text x="176" y="20" fill="#5a3d1a">traverse</text></svg>'''

ROWS=[  # page, énigme, réponse, contenu, cachette par défaut
 (1, "Le mot secret", "LUNE", "Пакетик №1 самосвала", "Sous un coussin du canapé"),
 (2, "La devinette du jardin", "L'escargot", "Пакетик №2 самосвала", "Sous le sapin de Noël"),
 (3, "La suite mystère (J F M A M J ?)", "J", "Пакетик №3 самосвала", "Derrière l'étagère"),
 (4, "Le garage d'Anatole", "La bleue", "Инструкция самосвала", "Sous le tapis de la chambre des enfants"),
 (5, "СТРОЙКА 1 · Le camion-benne (Technic 42233), 10 min", "—", "—", "—"),
 (6, "Les chiffres à l'envers", "5", "Пакетик №1 экскаватора", "Boîte de mouchoirs, sur la table"),
 (7, "L'invention", "L'engrenage", "Пакетик №2 экскаватора", "Salle de bain, près de la poubelle"),
 (8, "Le garage du chantier (3 véhicules, 10 roues)", "2 voitures", "Пакетик №3 экскаватора", "En bas du frigo"),
 (9, "Les camions du chantier (1, 2, 4, 7, 11, ?)", "16", "Инструкция экскаватора", "Chambre des enfants, sous la boîte de jeux du milieu"),
 (10, "СТРОЙКА 2 · La pelleteuse (Technic 42233), 10 min", "—", "—", "—"),
 (11, "СТРОЙКА 3 · Le pont en DUPLO, 10 min (детали и карточку выдаёт взрослый)", "—", "—", "—"),
 (12, "La devinette de la nuit", "La lettre N", "Дешифратор №1 (буквы)", "Sous le tapis de l'entrée"),
 (13, "La dernière page", "L'âge", "Дешифратор №2 (символы) + записка с ключом", "Sur le bureau de Lev"),
 (14, "Le message secret (шифровка на сайте)", "тайник библиотеки", "Библиотека: книги и игра для именинника", "Dans le lit (детская)"),
]
rows="".join(f'<tr class="{"m" if r[2]=="—" else ""}"><td>{r[0]}</td><td>{html.escape(r[1])}</td><td>{html.escape(r[2])}</td><td>{html.escape(r[3])}</td><td>{html.escape(r[4])}</td><td class="box"></td></tr>' for r in ROWS)
LABELS=["Sac n°1 · Le camion-benne","Sac n°2 · Le camion-benne","Sac n°3 · Le camion-benne","Notice du camion-benne",
 "Sac n°1 · La pelleteuse","Sac n°2 · La pelleteuse","Sac n°3 · La pelleteuse","Notice de la pelleteuse",
 "Décodeur n°1","Décodeur n°2 + le papier codé","La boîte d'Anatole"]
labels="".join(f'<div class="lab"><small>Le carnet d\'Anatole</small>{html.escape(l)}</div>' for l in LABELS)
def road():
    dash="".join(f'<rect x="{10+i*30}" y="27" width="18" height="4" fill="#fff"/>' for i in range(9))
    return f'<svg viewBox="0 0 280 58" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="280" height="58" fill="#55595f"/><rect x="0" y="3" width="280" height="2" fill="#fff"/><rect x="0" y="53" width="280" height="2" fill="#fff"/>{dash}</svg>'
doc=f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Fiches à imprimer</title><style>
@page{{size:A4;margin:12mm}}
body{{font-family:"Fira Sans","DejaVu Sans",sans-serif;color:#2b2b36;font-size:9.6pt;margin:0}}
h1,h2,h3{{font-family:"Comic Relief","Fira Sans",sans-serif;color:#1d3a8a;margin:0 0 4mm}}
h1{{font-size:20pt}} h2{{font-size:16pt}} h3{{font-size:12.5pt;margin-top:4mm}}
.page{{page-break-after:always}} .page:last-child{{page-break-after:auto}}
table{{border-collapse:collapse;width:100%;font-size:8.6pt}} td,th{{border:1px solid #b9cbe8;padding:.9mm 1.6mm;text-align:left;vertical-align:top}}
th{{background:#eef3fb}} tr.m td{{background:#e6f4ea;font-weight:600}} td.box{{width:7mm}}
ul,ol{{margin:1mm 0 2mm;padding-left:5mm}} li{{margin:.6mm 0}}
.card{{height:128mm;box-sizing:border-box;padding:6mm 8mm;border:2px solid #1d3a8a;border-radius:4mm;position:relative;overflow:hidden}}
.cut{{border:0;border-top:2px dashed #888;margin:5mm 0;position:relative}} .cut::after{{content:"✂ découper";position:absolute;right:0;top:-3.5mm;background:#fff;font-size:8pt;color:#888;padding-left:2mm}}
.tag{{position:absolute;top:5mm;right:8mm;font-family:"Comic Relief",sans-serif;color:#d1283a;font-size:12pt}}
.big{{font-size:11.5pt;line-height:1.35}} .big p{{margin:0 0 2mm}} .row{{display:flex;gap:6mm;align-items:center}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:0}} .lab{{border:1.5px dashed #888;height:34mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;font-family:"Comic Relief",sans-serif;font-size:17pt;color:#1d3a8a;padding:3mm}}
.lab small{{font-size:9pt;color:#d1283a;font-family:"Fira Sans",sans-serif;margin-bottom:2mm}}
.strip{{border:1px dashed #888;padding:3mm;margin:6mm 0}} .note{{font-size:9pt;color:#555}}
.dot{{display:inline-block;width:3.2mm;height:3.2mm;border-radius:50%;vertical-align:middle;border:1px solid #333}} .steps{{font-size:12.5pt;line-height:1.4;padding-left:7mm}} .steps li{{margin:2.5mm 0}}
.sym{{display:inline-block;width:22mm;height:16mm;border:2px solid #1d3a8a;border-radius:2mm;vertical-align:middle;margin-left:3mm}}
.legend span{{display:inline-block;width:10mm;height:3mm;border:1px solid #5a3d1a;margin-right:1.5mm;vertical-align:middle}}
</style></head><body>

<section class="page">
<h1>Квест «Le carnet d'Anatole» — подготовка</h1>
<p>Сайт: <b>nsviattsau.github.io/quete-r8</b>. При первом запуске придумайте 4-значный код и впишите имена детей. Тайники можно поменять в «Mode parent».</p>
<table><tr><th>Стр.</th><th>Загадка / стройка</th><th>Ответ</th><th>Что положить в тайник</th><th>Тайник по умолчанию</th><th>✓</th></tr>{rows}</table>
<h3>Что подготовить</h3>
<ul>
<li><b>LEGO Technic 42233</b> (самосвал и экскаватор): разберите модели, детали каждой разложите на <b>3 пакетика</b>; бумажные инструкции из коробки — каждую целиком в свой тайник. Наклейте этикетки со страницы 3.</li>
<li><b>Дешифраторы:</b> круг с буквами — в тайник стр. 12, круг с символами вместе с запиской — в тайник стр. 13. Записка: «Placez le A en face du» + символ, который выберете, и ниже символ, стоящий напротив буквы-ключа (по умолчанию <b>D</b>). Ключ и тайник библиотеки задаются в «Mode parent», там же видно, как выглядит шифровка.</li>
<li><b>Мост из Duplo:</b> отметьте на полу «реку» (синяя лента или полотенце) шириной чуть меньше самой длинной детали Duplo, которая у вас есть. Детали Duplo (кирпичики для опор, длинные кирпичи или пластины для настила) и карточку «Le défi du pont» (стр. 2) вы выдаёте сами в начале стройки 3. Проверьте заранее, что самосвал проезжает по мосту.</li>
<li>Коробка «La boîte d'Anatole» для находок. Библиотека (книги и игра для именинника) — в тайнике из шифровки. Наборы LEGO для каждого ребёнка вручаете на экране с сюрпризом.</li>
</ul>
</section>

<section class="page">
<div class="card"><div class="tag">Fiche du défi · morceau 1/2</div>
<h2>Le défi du pont</h2>
<p class="big">Le camion-benne doit traverser la rivière ! Construisez :</p>
<ol class="steps"><li>un <b>pilier</b> de chaque côté de la rivière (les briques ne touchent pas l'eau !) ;</li><li>le <b>tablier</b> : de longues briques ou des plaques posées d'un pilier à l'autre.</li></ol>
<svg viewBox="0 0 520 210" width="470" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans" font-size="13">
<rect x="150" y="170" width="220" height="22" fill="#9cc7ef"/><text x="260" y="186" text-anchor="middle" fill="#1d3a8a">la rivière</text>
<line x1="10" y1="170" x2="510" y2="170" stroke="#3a3a46" stroke-width="2"/>
<g stroke="#5a3d1a" stroke-width="1.5">
<rect x="60" y="148" width="88" height="22" rx="3" fill="#e05561"/><rect x="66" y="142" width="12" height="6" rx="2" fill="#e05561"/><rect x="88" y="142" width="12" height="6" rx="2" fill="#e05561"/><rect x="110" y="142" width="12" height="6" rx="2" fill="#e05561"/><rect x="132" y="142" width="12" height="6" rx="2" fill="#e05561"/><rect x="82" y="126" width="88" height="22" rx="3" fill="#f2b632"/><rect x="88" y="120" width="12" height="6" rx="2" fill="#f2b632"/><rect x="110" y="120" width="12" height="6" rx="2" fill="#f2b632"/><rect x="132" y="120" width="12" height="6" rx="2" fill="#f2b632"/><rect x="154" y="120" width="12" height="6" rx="2" fill="#f2b632"/><rect x="60" y="104" width="88" height="22" rx="3" fill="#1f8a4c"/><rect x="66" y="98" width="12" height="6" rx="2" fill="#1f8a4c"/><rect x="88" y="98" width="12" height="6" rx="2" fill="#1f8a4c"/><rect x="110" y="98" width="12" height="6" rx="2" fill="#1f8a4c"/><rect x="132" y="98" width="12" height="6" rx="2" fill="#1f8a4c"/><rect x="82" y="82" width="88" height="22" rx="3" fill="#5b8fd6"/><rect x="88" y="76" width="12" height="6" rx="2" fill="#5b8fd6"/><rect x="110" y="76" width="12" height="6" rx="2" fill="#5b8fd6"/><rect x="132" y="76" width="12" height="6" rx="2" fill="#5b8fd6"/><rect x="154" y="76" width="12" height="6" rx="2" fill="#5b8fd6"/><rect x="372" y="148" width="88" height="22" rx="3" fill="#e05561"/><rect x="378" y="142" width="12" height="6" rx="2" fill="#e05561"/><rect x="400" y="142" width="12" height="6" rx="2" fill="#e05561"/><rect x="422" y="142" width="12" height="6" rx="2" fill="#e05561"/><rect x="444" y="142" width="12" height="6" rx="2" fill="#e05561"/><rect x="350" y="126" width="88" height="22" rx="3" fill="#f2b632"/><rect x="356" y="120" width="12" height="6" rx="2" fill="#f2b632"/><rect x="378" y="120" width="12" height="6" rx="2" fill="#f2b632"/><rect x="400" y="120" width="12" height="6" rx="2" fill="#f2b632"/><rect x="422" y="120" width="12" height="6" rx="2" fill="#f2b632"/><rect x="372" y="104" width="88" height="22" rx="3" fill="#1f8a4c"/><rect x="378" y="98" width="12" height="6" rx="2" fill="#1f8a4c"/><rect x="400" y="98" width="12" height="6" rx="2" fill="#1f8a4c"/><rect x="422" y="98" width="12" height="6" rx="2" fill="#1f8a4c"/><rect x="444" y="98" width="12" height="6" rx="2" fill="#1f8a4c"/><rect x="350" y="82" width="88" height="22" rx="3" fill="#5b8fd6"/><rect x="356" y="76" width="12" height="6" rx="2" fill="#5b8fd6"/><rect x="378" y="76" width="12" height="6" rx="2" fill="#5b8fd6"/><rect x="400" y="76" width="12" height="6" rx="2" fill="#5b8fd6"/><rect x="422" y="76" width="12" height="6" rx="2" fill="#5b8fd6"/>
<rect x="110" y="60" width="300" height="22" rx="3" fill="#e9c27a"/></g>
<text x="104" y="200" text-anchor="middle" fill="#d1283a">pilier</text><text x="416" y="200" text-anchor="middle" fill="#d1283a">pilier</text>
<text x="260" y="76" text-anchor="middle" fill="#3a3a46">le tablier</text></svg>
</div>
<hr class="cut">
<div class="card"><div class="tag">Fiche du défi · morceau 2/2</div>
<h2>Astuces d'ingénieur</h2>
<ul class="steps"><li>Croisez les briques comme dans un mur : une brique à cheval sur deux. Le pilier est bien plus solide !</li><li>Un pilier large tient mieux qu'un pilier fin.</li><li>Les deux piliers doivent avoir la même hauteur, sinon la route penche.</li><li>Le test : le camion-benne chargé traverse sans que le pont bouge.</li></ul>
<p class="big"><b>Chacun pose ses briques :</b> une équipe construit un pilier, l'autre équipe le deuxième, et tout le monde ensemble pose le tablier.</p>
</div>
</section>

<section class="page">
<p class="note">Записка лежит вместе с дешифратором №2 (стр. 13). Нарисуйте в рамках символы с вашего дешифратора №2 тем же цветом; рамку «La lettre-clé» оставьте пустой, её заполнят дети.</p>
<div class="card" style="height:auto;padding:8mm 10mm"><div class="tag">TOP SECRET</div>
<h2>Le papier codé d'Anatole</h2>
<ol class="steps"><li>Prenez le <b>décodeur n°2</b> (la roue aux symboles).</li>
<li>Tournez la roue : placez le <b>A</b> en face de ce symbole :<span class="sym"></span></li>
<li>Cherchez maintenant ce symbole :<span class="sym"></span><br>La lettre en face, c'est la <b>LETTRE-CLÉ</b> !</li>
<li>La lettre-clé : <span class="sym" style="width:16mm"></span> &nbsp;Gardez-la pour le message secret.</li></ol>
<p class="big" style="text-align:right;font-family:'Comic Relief',sans-serif;color:#d1283a">Anatole</p></div><hr class="cut"><div class="card" style="height:auto;padding:8mm 10mm"><div class="tag">TOP SECRET</div>
<h2>Le papier codé d'Anatole</h2>
<ol class="steps"><li>Prenez le <b>décodeur n°2</b> (la roue aux symboles).</li>
<li>Tournez la roue : placez le <b>A</b> en face de ce symbole :<span class="sym"></span></li>
<li>Cherchez maintenant ce symbole :<span class="sym"></span><br>La lettre en face, c'est la <b>LETTRE-CLÉ</b> !</li>
<li>La lettre-clé : <span class="sym" style="width:16mm"></span> &nbsp;Gardez-la pour le message secret.</li></ol>
<p class="big" style="text-align:right;font-family:'Comic Relief',sans-serif;color:#d1283a">Anatole</p></div>
</section>

<section class="page">
<h2>Étiquettes</h2><p class="note">Découper et coller sur les sacs, les morceaux de notice et la boîte.</p>
<div class="grid">{labels}</div>
</section>
</body></html>'''
open('fiches.html','w').write(doc)
print("ok", [round(v,1) for v in y])
