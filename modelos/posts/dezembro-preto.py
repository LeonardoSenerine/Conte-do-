"""Slide final em preto "me chama no direct.": o ponto azul gigante aceso como assinatura. Sem foto.
Gerar: python3 dezembro-preto.py && node ../render.mjs dezembro-preto.html saida 1080 1440 1 panorama"""
E_ = "../../elementos/"
CSS = r'''
* { box-sizing:border-box; margin:0; padding:0; }
body { width:1080px; height:1440px; overflow:hidden; position:relative; background:#0b0b0c; font-family:"Inter Tight",sans-serif; color:#f2efea; }
.a { position:absolute; white-space:nowrap; }
.moldura { left:34px; top:34px; width:1012px; height:1372px; border:1.5px solid rgba(242,239,234,.55); z-index:2; }
.top { font-family:"JetBrains Mono",monospace; font-size:22px; z-index:5; letter-spacing:.02em; }
.ponto-g { left:150px; top:470px; width:780px; height:780px; border-radius:50%; z-index:1;
  background:radial-gradient(circle at 38% 34%, #b8e2ff 0, #4aa3ea 24%, #0a63b2 62%, #064a8a 100%); }
.halo { left:-100px; top:250px; width:1280px; height:1280px; border-radius:50%; z-index:0; background:radial-gradient(closest-side, rgba(58,155,240,.55), rgba(10,99,178,.3) 55%, transparent 100%); }
.h { font-weight:800; font-size:208px; line-height:.86; letter-spacing:-.065em; text-transform:lowercase; z-index:5; }
.h i { font-family:"Instrument Serif",serif; font-weight:400; font-style:italic; letter-spacing:-.03em; font-size:1.1em; color:#7db4ec; }
.apoio { font-weight:600; font-size:46px; line-height:1.1; letter-spacing:-.035em; z-index:5; }
.apoio span { opacity:.6; }
.mono { font-family:"JetBrains Mono",monospace; font-size:24px; letter-spacing:.1em; z-index:5; }
'''
E = [
 '<div class="a moldura"></div>',
 '<p class="a top" style="left:80px;top:78px">@senerine.dev</p>',
 '<p class="a top" style="right:92px;top:78px;opacity:.7">salva pra depois</p>',
 '<div class="a halo"></div>',
 '<div class="a ponto-g"></div>',
 '<h1 class="a h" style="left:72px;top:170px">me chama<br>no <i>direct.</i></h1>',
 '<p class="a apoio" style="left:72px;top:1200px">Quem responde sou eu.<br><span>Dá tempo de começar.</span></p>',
]
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="../../fontes/fontes.css"><style>{CSS}</style></head>
<body>{"".join(E)}<script>document.fonts.ready.then(() => document.body.dataset.ok = 1)</script></body></html>'''
open("dezembro-preto.html", "w").write(html)
