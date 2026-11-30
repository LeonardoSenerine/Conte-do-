"""Capa "dezembro tem prazo", grid quebrado: título em zigue-zague, "prazo." gigante atrás do saco, saco sangrando pela borda,
frase em tira de papel torta e CTA em pílula girada. Imagem: elementos/senerine/saco-noel-recorte.png (recorte-saco.py).
Gerar: python3 dezembro-saco.py && node ../render.mjs dezembro-saco.html saida 1080 1440 1 panorama"""
E_ = "../../elementos/"
CSS = r'''
* { box-sizing:border-box; margin:0; padding:0; }
body { width:1080px; height:1440px; overflow:hidden; position:relative; background:#000; font-family:"Inter Tight",sans-serif; color:#f2efea; }
.a { position:absolute; white-space:nowrap; }
.h { font-weight:800; font-size:238px; line-height:.8; letter-spacing:-.065em; text-transform:lowercase; z-index:4; }
.prazo { font-family:"Instrument Serif",serif; font-style:italic; font-size:385px; line-height:.8; letter-spacing:-.04em; color:#0a63b2; z-index:1; }
.ponto { display:inline-block; width:.12em; height:.12em; border-radius:50%; background:radial-gradient(circle at 40% 38%, #8fd0ff, #3a9bf0 45%, #0a63b2); box-shadow:0 0 40px rgba(58,155,240,.95); margin-left:.04em; }
.foto { left:-70px; top:500px; width:1200px; z-index:2; filter:drop-shadow(0 30px 40px rgba(0,0,0,.6)); }
.tira { z-index:6; background:#f2efea; color:#121112; font-weight:800; font-size:38px; line-height:1.1; letter-spacing:-.035em; padding:22px 34px 24px 34px; white-space:normal; width:400px; rotate:-5deg; box-shadow:0 18px 30px -12px rgba(0,0,0,.8); clip-path:polygon(0 3%, 4% 0, 12% 4%, 24% 0, 38% 3%, 52% 0, 66% 4%, 80% 0, 100% 3%, 100% 97%, 90% 100%, 74% 96%, 60% 100%, 44% 97%, 30% 100%, 14% 96%, 0 100%); }
.tira em { font-style:normal; color:#0a63b2; }
.cta { z-index:7; rotate:-8deg; background:#0a63b2; color:#fff; font-weight:800; font-size:42px; letter-spacing:-.03em; padding:20px 34px 22px 38px; border-radius:60px; display:flex; gap:16px; align-items:center; box-shadow:0 0 0 3px #000, 0 0 0 5px rgba(255,255,255,.25), 0 16px 44px -8px rgba(10,99,178,.95); }
.cta b { font-family:"JetBrains Mono",monospace; font-weight:500; }
'''
E = [
 '<p class="a prazo" style="left:10px;top:372px">prazo</p>',
 '<span class="a ponto" style="left:772px;top:566px;width:54px;height:54px;z-index:1"></span>',
 '<p class="a h" style="left:-14px;top:70px;rotate:-4deg">dezembro</p>',
 '<p class="a h" style="left:560px;top:232px;rotate:-4deg">tem</p>',
 f'<img class="a foto" src="{E_}senerine/saco-noel-recorte.png">',
 '<div class="a tira" style="left:18px;top:770px">janeiro cobra o que você deixou <em>pra depois.</em></div>',
 '<div class="a cta" style="left:640px;top:1290px">arrasta pra ver <b>→</b></div>',
]
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="../../fontes/fontes.css"><style>{CSS}</style></head>
<body>{"".join(E)}<script>document.fonts.ready.then(() => document.body.dataset.ok = 1)</script></body></html>'''
open("dezembro-saco.html", "w").write(html)
