"""Slide final em preto "me chama no direct.": uma conversa de direct em balões grandes. O leitor manda a primeira mensagem
(cinza), a resposta vem em azul e o ponto azul é o indicador de "digitando". Sem foto, sem selo.
Gerar: python3 dezembro-preto.py && node ../render.mjs dezembro-preto.html saida 1080 1440 1 panorama"""
CSS = r'''
* { box-sizing:border-box; margin:0; padding:0; }
body { width:1080px; height:1440px; overflow:hidden; position:relative; background:#0b0b0c; font-family:"Inter Tight",sans-serif; color:#f2efea; }
.a { position:absolute; }
.moldura { left:34px; top:34px; width:1012px; height:1372px; border:1.5px solid rgba(242,239,234,.5); }
.top { font-family:"JetBrains Mono",monospace; font-size:22px; letter-spacing:.02em; white-space:nowrap; }
.h { font-weight:800; font-size:196px; line-height:.86; letter-spacing:-.065em; text-transform:lowercase; white-space:nowrap; }
.h i { font-family:"Instrument Serif",serif; font-weight:400; font-style:italic; letter-spacing:-.03em; font-size:1.1em; color:#7db4ec; }
.ponto { display:inline-block; width:.15em; height:.15em; border-radius:50%; background:radial-gradient(circle at 40% 38%, #8fd0ff, #3a9bf0 45%, #0a63b2); box-shadow:0 0 34px rgba(58,155,240,.9); margin-left:.05em; }
.lab { font-family:"JetBrains Mono",monospace; font-size:22px; letter-spacing:.08em; opacity:.55; white-space:nowrap; }
.bal { font-weight:600; font-size:56px; line-height:1.1; letter-spacing:-.035em; padding:38px 52px 42px; border-radius:68px; }
.eu { background:#232326; color:#f2efea; border-bottom-right-radius:16px; }
.resp { background:#0a63b2; color:#fff; border-bottom-left-radius:16px; box-shadow:0 0 90px -10px rgba(58,155,240,.6); }
.dig { background:#161618; border-radius:60px; border-bottom-left-radius:14px; padding:34px 44px; display:flex; gap:20px; align-items:center; }
.dig i { width:30px; height:30px; border-radius:50%; background:#3a3a3e; display:block; }
.dig i:last-child { background:radial-gradient(circle at 40% 38%, #8fd0ff, #3a9bf0 45%, #0a63b2); box-shadow:0 0 30px rgba(58,155,240,.95); }
.fim { font-weight:800; font-size:52px; letter-spacing:-.04em; }
.fim span { opacity:.55; font-weight:600; }
'''
E = [
 '<div class="a moldura"></div>',
 '<p class="a top" style="left:80px;top:78px">@senerine.dev</p>',
 '<p class="a top" style="right:92px;top:78px;opacity:.7">salva pra depois</p>',
 '<h1 class="a h" style="left:72px;top:150px">me chama<br>no <i>direct.</i></h1>',
 '<p class="a lab" style="right:92px;top:560px">você, agora</p>',
 '<div class="a bal eu" style="right:80px;top:606px;width:760px">oi, quero meu janeiro cheio</div>',
 '<p class="a lab" style="left:92px;top:842px">senerine.dev</p>',
 '<div class="a bal resp" style="left:80px;top:888px;width:850px">Oi! Me conta do seu negócio.</div>',
 '<div class="a dig" style="left:80px;top:1112px"><i></i><i></i><i></i></div>',
 '<p class="a fim" style="left:72px;top:1262px">Quem responde sou eu. <span>Dá tempo.</span></p>',
]
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="../../fontes/fontes.css"><style>{CSS}</style></head>
<body>{"".join(E)}<script>document.fonts.ready.then(() => document.body.dataset.ok = 1)</script></body></html>'''
open("dezembro-preto.html", "w").write(html)
