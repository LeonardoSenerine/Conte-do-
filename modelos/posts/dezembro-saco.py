"""Capa "dezembro tem prazo": o saco de dinheiro azul na mão de luva do Noel, sobre preto.
Imagem: elementos/senerine/saco-noel.webp (gerada no Canva). Etiqueta amarrada no nó com "prazo: 31 dez".
Gerar: python3 dezembro-saco.py && node ../render.mjs dezembro-saco.html saida 1080 1440 1 panorama"""
E_ = "../../elementos/"
CSS = r'''
* { box-sizing:border-box; margin:0; padding:0; }
body { width:1080px; height:1440px; overflow:hidden; position:relative; background:#000; font-family:"Inter Tight",sans-serif; color:#f2efea; }
.a { position:absolute; }
.top { font-family:"JetBrains Mono",monospace; font-size:22px; letter-spacing:.02em; z-index:8; color:#f2efea; opacity:.9; }
.h { font-weight:800; font-size:186px; line-height:.86; letter-spacing:-.06em; text-transform:lowercase; z-index:4; }
.h i { font-family:"Instrument Serif",serif; font-weight:400; font-style:italic; letter-spacing:-.02em; font-size:1.1em; color:#7db4ec; }
.ponto { display:inline-block; width:.16em; height:.16em; border-radius:50%; background:radial-gradient(circle at 40% 38%, #8fd0ff, #3a9bf0 45%, #0a63b2); box-shadow:0 0 34px rgba(58,155,240,.95); margin-left:.05em; }
.foto { left:-10px; top:470px; width:1080px; z-index:2; mix-blend-mode:screen; -webkit-mask-image:linear-gradient(180deg, transparent 0, #000 90px); mask-image:linear-gradient(180deg, transparent 0, #000 90px); }
.etq { z-index:6; background:#f2efea; color:#121112; font-family:"JetBrains Mono",monospace; font-weight:700; font-size:22px; letter-spacing:.04em; padding:22px 26px 14px 52px; rotate:-9deg; transform-origin:70px 0; box-shadow:0 14px 22px -8px rgba(0,0,0,.7); clip-path:polygon(0 0, 100% 0, 100% 100%, 0 100%, 0 26%, 14px 16%, 0 6%); }
.glow { left:-160px; top:640px; width:1400px; height:1100px; background:radial-gradient(closest-side, rgba(10,99,178,.95), rgba(10,99,178,.35) 55%, transparent 100%); z-index:0; }
.g31 { font-weight:800; font-size:900px; line-height:.8; letter-spacing:-.07em; color:transparent; -webkit-text-stroke:3px #2f86d6; z-index:1; rotate:-7deg; opacity:.5; }
.v { font-family:"JetBrains Mono",monospace; font-size:21px; letter-spacing:.32em; color:#f2efea; opacity:.5; rotate:90deg; transform-origin:left top; z-index:7; white-space:nowrap; }
.nota { font-family:"JetBrains Mono",monospace; font-size:24px; z-index:8; opacity:.85; letter-spacing:.01em; }
'''
sel = '<svg class="a" style="left:40px;top:1040px;z-index:6;rotate:-14deg" width="250" height="250" viewBox="0 0 250 250"><defs><path id="cc" d="M125 125 m-92 0 a92 92 0 1 1 184 0 a92 92 0 1 1 -184 0"/></defs><circle cx="125" cy="125" r="120" fill="#0a63b2"/><circle cx="125" cy="125" r="112" fill="none" stroke="#f2efea" stroke-width="2"/><circle cx="125" cy="125" r="62" fill="none" stroke="#f2efea" stroke-width="1.5"/><text font-family="JetBrains Mono" font-weight="700" font-size="19" letter-spacing="4.4" fill="#f2efea"><textPath href="#cc">ABRA ANTES DE JANEIRO · ABRA ANTES · </textPath></text><text x="125" y="146" text-anchor="middle" font-family="Inter Tight" font-weight="800" font-size="62" letter-spacing="-3" fill="#f2efea">31</text></svg>'
E = [
 '<div class="a glow"></div>',
 '<p class="a g31" style="left:150px;top:520px">31</p>',
 sel,
 '<p class="a top" style="left:72px;top:54px">@senerine.dev</p>',
 '<p class="a top" style="right:72px;top:54px">01 / 08 · arrasta pra ver o que tem dentro →</p>',
 '<h1 class="a h" style="left:60px;top:116px">dezembro<br>tem <i>prazo</i><span class="ponto"></span></h1>',
 f'<img class="a foto" src="{E_}senerine/saco-noel.webp">',
 # barbante e etiqueta no nó do saco
 '<svg class="a" style="left:0;top:0;z-index:5" width="1080" height="1440"><path d="M577 806 C530 838 480 850 446 890" fill="none" stroke="#d8d3c8" stroke-width="2.4"/></svg>',
 '<div class="a etq" style="left:372px;top:882px">prazo: 31 dez</div>',
 '<p class="a v" style="left:1008px;top:900px">DEZEMBRO · VENDAS · JANEIRO</p>',
 '<p class="a nota" style="left:72px;top:456px;width:300px;line-height:1.4">janeiro cobra o que você deixou pra depois</p>',
]
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="../../fontes/fontes.css"><style>{CSS}</style></head>
<body>{"".join(E)}<script>document.fonts.ready.then(() => document.body.dataset.ok = 1)</script></body></html>'''
open("dezembro-saco.html", "w").write(html)
