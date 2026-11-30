"""Capa "dezembro tem prazo": o saco de dinheiro na mão do Noel (manga vermelha, luva branca), sobre preto.
Imagem: elementos/senerine/saco-noel-recorte.png (gerada no Canva). Etiqueta amarrada no nó com "prazo: 31 dez".
Gerar: python3 dezembro-saco.py && node ../render.mjs dezembro-saco.html saida 1080 1440 1 panorama"""
E_ = "../../elementos/"
CSS = r'''
* { box-sizing:border-box; margin:0; padding:0; }
body { width:1080px; height:1440px; overflow:hidden; position:relative; background:#fbfaf7; font-family:"Inter Tight",sans-serif; color:#121112; }
.a { position:absolute; }
.top { font-family:"JetBrains Mono",monospace; font-size:22px; letter-spacing:.02em; z-index:8; color:#121112; opacity:.9; }
.h { font-weight:800; font-size:186px; line-height:.86; letter-spacing:-.06em; text-transform:lowercase; z-index:4; }
.h i { font-family:"Instrument Serif",serif; font-weight:400; font-style:italic; letter-spacing:-.02em; font-size:1.1em; color:#0a63b2; }
.ponto { display:inline-block; width:.16em; height:.16em; border-radius:50%; background:radial-gradient(circle at 40% 38%, #8fd0ff, #3a9bf0 45%, #0a63b2); box-shadow:0 0 34px rgba(58,155,240,.95); margin-left:.05em; }
.foto { left:-20px; top:400px; width:1100px; z-index:2; filter:drop-shadow(0 40px 34px rgba(0,0,0,.28)); }
.etq { z-index:6; background:#f2efea; color:#121112; font-family:"JetBrains Mono",monospace; font-weight:700; font-size:22px; letter-spacing:.04em; padding:22px 26px 14px 52px; rotate:-9deg; transform-origin:70px 0; box-shadow:0 10px 18px -6px rgba(0,0,0,.45); border:1px solid #d9d4c8; clip-path:polygon(0 0, 100% 0, 100% 100%, 0 100%, 0 26%, 14px 16%, 0 6%); }
.glow { left:-160px; top:640px; width:1400px; height:1100px; background:radial-gradient(closest-side, rgba(10,99,178,.95), rgba(10,99,178,.35) 55%, transparent 100%); z-index:0; }
.g31 { font-weight:800; font-size:900px; line-height:.8; letter-spacing:-.07em; color:transparent; -webkit-text-stroke:3px #2f86d6; z-index:1; rotate:-7deg; opacity:.5; }
.v { font-family:"JetBrains Mono",monospace; font-size:21px; letter-spacing:.32em; color:#121112; opacity:.5; rotate:90deg; transform-origin:left top; z-index:7; white-space:nowrap; }
.nota { font-family:"JetBrains Mono",monospace; font-size:24px; z-index:8; opacity:.85; letter-spacing:.01em; color:#121112; }
'''
E = [
 '<h1 class="a h" style="left:60px;top:84px">dezembro<br>tem <i>prazo</i><span class="ponto"></span></h1>',
 f'<img class="a foto" src="{E_}senerine/saco-noel-recorte.png">',
 '<svg class="a" style="left:0;top:0;z-index:5" width="1080" height="1440"><path d="M512 782 C470 812 420 826 380 868" fill="none" stroke="#3a3835" stroke-width="2.4"/></svg>',
 '<div class="a etq" style="left:312px;top:858px">prazo: 31 dez</div>',
 '<p class="a v" style="left:1018px;top:860px">DEZEMBRO · VENDAS · JANEIRO</p>',
 '<p class="a nota" style="left:72px;top:430px;width:300px;line-height:1.4">janeiro cobra o que você deixou pra depois</p>',
]
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="../../fontes/fontes.css"><style>{CSS}</style></head>
<body>{"".join(E)}<script>document.fonts.ready.then(() => document.body.dataset.ok = 1)</script></body></html>'''
open("dezembro-saco.html", "w").write(html)
