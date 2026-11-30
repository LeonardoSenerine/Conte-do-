"""Capa "dezembro tem prazo": o saco de dinheiro na mão do Noel (manga vermelha, luva branca) sobre preto.
Imagem: elementos/senerine/saco-noel.webp (gerada no Canva). CTA em pílula azul. Versão clara: ver git (saco-noel-recorte).
Gerar: python3 dezembro-saco.py && node ../render.mjs dezembro-saco.html saida 1080 1440 1 panorama"""
E_ = "../../elementos/"
CSS = r'''
* { box-sizing:border-box; margin:0; padding:0; }
body { width:1080px; height:1440px; overflow:hidden; position:relative; background:#000; font-family:"Inter Tight",sans-serif; color:#f2efea; }
.a { position:absolute; }
.h { font-weight:800; font-size:186px; line-height:.86; letter-spacing:-.06em; text-transform:lowercase; z-index:4; }
.h i { font-family:"Instrument Serif",serif; font-weight:400; font-style:italic; letter-spacing:-.02em; font-size:1.1em; color:#7db4ec; }
.ponto { display:inline-block; width:.16em; height:.16em; border-radius:50%; background:radial-gradient(circle at 40% 38%, #8fd0ff, #3a9bf0 45%, #0a63b2); box-shadow:0 0 34px rgba(58,155,240,.95); margin-left:.05em; }
.foto { left:-10px; top:430px; width:1080px; z-index:2; mix-blend-mode:screen; }
.fade { left:0; top:1240px; width:1080px; height:200px; z-index:3; background:linear-gradient(180deg, transparent, #000 85%); }
.frase { font-weight:700; font-size:40px; line-height:1.12; letter-spacing:-.03em; z-index:6; width:330px; text-shadow:0 2px 18px #000; }
.frase em { font-style:normal; color:#7db4ec; }
.cta { z-index:7; background:#0a63b2; color:#fff; font-weight:700; font-size:40px; letter-spacing:-.03em; padding:20px 34px 22px 38px; border-radius:60px; display:flex; gap:18px; align-items:center; box-shadow:0 0 0 2px rgba(255,255,255,.2), 0 14px 40px -8px rgba(10,99,178,.9); }
.cta b { font-family:"JetBrains Mono",monospace; font-weight:500; font-size:40px; }
.v { font-family:"JetBrains Mono",monospace; font-size:22px; letter-spacing:.3em; color:#f2efea; opacity:.8; rotate:90deg; transform-origin:left top; z-index:7; white-space:nowrap; }
'''
E = [
 '<h1 class="a h" style="left:60px;top:84px">dezembro<br>tem <i>prazo</i><span class="ponto"></span></h1>',
 '<p class="a frase" style="left:72px;top:436px">janeiro cobra o que você deixou <em>pra depois.</em></p>',
 f'<img class="a foto" src="{E_}senerine/saco-noel.webp">',
 '<div class="a fade"></div>',
 '<div class="a cta" style="left:72px;top:1296px">arrasta pra ver <b>→</b></div>',
 '<p class="a v" style="left:1020px;top:880px">DEZEMBRO · VENDAS · JANEIRO</p>',
]
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="../../fontes/fontes.css"><style>{CSS}</style></head>
<body>{"".join(E)}<script>document.fonts.ready.then(() => document.body.dataset.ok = 1)</script></body></html>'''
open("dezembro-saco.html", "w").write(html)
