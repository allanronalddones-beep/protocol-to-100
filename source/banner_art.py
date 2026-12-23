import math
CSS="""<meta charset=utf8><style>@font-face{font-family:F;src:url(F.ttf);font-weight:300 700}
*{margin:0;box-sizing:border-box}body{font-family:F;color:#0F4335;overflow:hidden;position:relative}
.t{position:absolute;font-weight:700;white-space:nowrap;line-height:1;letter-spacing:-.01em}.z{height:1.12em;width:1.12em;margin:-.2em -.2em -.205em -.02em;vertical-align:baseline;overflow:visible}svg.bg{position:absolute;left:0;top:0}</style>"""
def zero():
    r=''.join(f'<line x1="0" y1="-43" x2="0" y2="-52" transform="rotate({a})"/>' for a in range(0,360,30))
    return f'<svg class=z viewBox="-56 -56 112 112"><g stroke="#E8472B" stroke-width="6.5" stroke-linecap="round">{r}</g><circle r="26.5" fill="#FFF3D1" stroke="#E8472B" stroke-width="15"/></svg>'
def tree(x,y,s,c):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-7" y="-50" width="14" height="56" rx="6" fill="#6B3E22"/><circle cy="-95" r="52" fill="{c}"/><circle cx="-34" cy="-68" r="34" fill="{c}"/><circle cx="34" cy="-68" r="34" fill="{c}"/></g>'
def stone(x,y,n,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-7" y="-80" width="14" height="88" rx="5" fill="#6B3E22"/><path d="M-52 -118H34L62 -88L34 -58H-52a8 8 0 0 1 -8 -8V-110a8 8 0 0 1 8 -8Z" fill="#FFF3D1"/><text x="-8" y="-73" text-anchor="middle" font-family="F" font-weight="700" font-size="44" fill="#0F4335">{n}</text></g>'
def cloud(x,y,s):
    return f'<g transform="translate({x},{y}) scale({s})" fill="#FFE59A"><rect x="-120" y="-30" width="240" height="60" rx="30"/><circle cx="-35" cy="-35" r="48"/><circle cx="38" cy="-28" r="36"/></g>'
G1,G2,G3='#8CBF4B','#3F9457','#1C6B4C'
IC={'sun':'<g stroke="#fff" stroke-width="7" stroke-linecap="round">'+''.join(f'<line y1="-29" y2="-35" transform="rotate({a})"/>' for a in range(0,360,45))+'</g><circle r="21" fill="#fff"/><path d="M-10 4a11 11 0 0 0 20 0" fill="none" stroke="#F08A24" stroke-width="5" stroke-linecap="round"/><circle cx="-7" cy="-6" r="3" fill="#F08A24"/><circle cx="7" cy="-6" r="3" fill="#F08A24"/>',
'bell':'<g fill="#fff" transform="rotate(-25)"><rect x="-16" y="-5" width="32" height="10"/><rect x="-25" y="-20" width="12" height="40" rx="5"/><rect x="13" y="-20" width="12" height="40" rx="5"/><rect x="-35" y="-12" width="9" height="24" rx="4"/><rect x="26" y="-12" width="9" height="24" rx="4"/></g>',
'apple':'<path d="M0 -12C-9 -20 -27 -16 -27 5C-27 22 -14 33 -5 31Q0 29 5 31C14 33 27 22 27 5C27 -16 9 -20 0 -12Z" fill="#fff"/><path d="M0 -15Q-1 -25 4 -32" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M6 -21Q10 -34 24 -33Q21 -20 6 -21Z" fill="#fff"/>',
'people':'<g fill="#fff"><circle cx="-14" cy="-10" r="10"/><circle cx="14" cy="-10" r="10"/><path d="M-32 24V20a18 16 0 0 1 32 -9a18 16 0 0 1 32 9V24a4 4 0 0 1 -4 4H-28a4 4 0 0 1 -4 -4Z"/><path d="M0 -21C-7 -26 -10 -29 -10 -33C-10 -39 -3 -40 0 -35C3 -40 10 -39 10 -33C10 -29 7 -26 0 -21Z"/></g>',
'heart':'<path d="M0 28C-20 13 -29 3 -29 -9C-29 -27 -8 -31 0 -15C8 -31 29 -27 29 -9C29 3 20 13 0 28Z" fill="#fff"/>'}
PIL=[('Positivity','#F08A24','sun'),('Fitness','#E8472B','bell'),('Healthy Eating','#3F9457','apple'),('Relationships','#1F7A8C','people')]
def ic(c,k,z):return f'<svg viewBox="-50 -50 100 100" style="width:{z}px;height:{z}px;display:block"><circle r="50" fill="{c}"/>{IC[k]}</svg>'
row='<div style="position:absolute;left:0;width:2560px;top:800px;display:flex;justify-content:center;gap:20px">'+''.join(f'<div style="display:flex;align-items:center;gap:13px;background:#FFF3D1;border-radius:50px;padding:9px 27px 9px 9px;font-size:46px;font-weight:600;line-height:1;white-space:nowrap">{ic(c,k,74)}<span>{n}</span></div>' for n,c,k in PIL)+'</div>'
banner=CSS+f"""<body style="width:2560px;height:1440px;background:#FFC62E"><svg class=bg width=2560 height=1440>
{cloud(330,300,1.5)}{cloud(1290,210,1.2)}{cloud(2200,330,1.7)}{cloud(480,590,.75)}{cloud(2130,575,.7)}
<path d="M0 760C180 650 400 690 620 780C860 845 1700 845 1960 780C2180 690 2380 640 2560 690V1440H0Z" fill="{G1}"/>
{tree(90,752,.95,G2)}{tree(205,725,.7,G3)}{tree(2440,690,.95,G2)}{tree(2535,715,.7,G3)}
<path d="M0 900C300 790 560 860 900 910S1700 940 2050 850 2420 790 2560 810V1440H0Z" fill="{G2}"/>
{tree(465,868,.62,G3)}{tree(2085,862,.62,G3)}
<path d="M-40 1130C500 1060 900 1240 1500 1160S2300 900 2330 690" fill="none" stroke="#FFF3D1" stroke-width="0"/>
<path d="M700 1440C760 1290 1500 1270 1720 1140C1900 1030 1960 960 2180 905C2290 872 2330 850 2335 799L2352 798C2362 850 2340 895 2240 925C2080 985 2060 1060 1960 1170C1820 1320 1400 1330 1330 1440Z" fill="#FFE59A"/>
{stone(340,872,60,1.05)}{stone(2210,872,90,1.0)}
<path d="M0 1200C420 1080 700 1190 960 1440H0Z" fill="{G3}"/><path d="M1500 1440C1800 1280 2200 1130 2560 1150V1440Z" fill="{G3}"/>
{tree(190,1165,1.9,G1)}{tree(420,1180,1.3,"#F08A24")}{tree(2380,1180,1.9,G1)}{tree(2160,1230,1.2,"#F08A24")}
</svg><div class=t style="left:0;width:2560px;text-align:center;top:536px;font-size:164px">Protocol to 10{zero()}</div>
<div class=t style="left:0;width:2560px;text-align:center;top:716px;font-size:49px;font-weight:600;letter-spacing:0">Spreading positivity and well-being, for the good of humanity</div>{row}"""
avatar=CSS+f"""<body style="width:800px;height:800px;background:#FFC62E"><svg class=bg width=800 height=800>
<path d="M0 560C200 480 380 540 520 570S720 560 800 520V800H0Z" fill="{G1}"/><path d="M0 660C220 570 480 640 800 610V800H0Z" fill="{G2}"/>
<path d="M330 800C350 730 500 720 520 665C530 640 500 632 480 627L500 624C560 632 590 650 575 690C560 740 500 750 490 800Z" fill="#FFE59A"/></svg>
<div class=t style="left:0;width:800px;text-align:center;top:230px;font-size:300px;letter-spacing:-.02em">10{zero()}</div>"""
pos=[(196,598),(332,640),(468,640),(604,598)]
avatar=CSS+f"""<body style="width:800px;height:800px;background:#FFC62E"><svg class=bg width=800 height=800>
<path d="M0 500C200 440 380 490 520 505S720 500 800 470V800H0Z" fill="{G1}"/><path d="M0 575C220 520 480 570 800 545V800H0Z" fill="{G3}"/></svg>
<div class=t style="left:0;width:800px;text-align:center;top:165px;font-size:300px;letter-spacing:-.02em">10{zero()}</div>
"""+''.join(f'<div style="position:absolute;left:{x-62}px;top:{y-62}px;border:7px solid #FFF3D1;border-radius:50%">{ic(c,k,110)}</div>' for (x,y),(n,c,k) in zip(pos,PIL))
open('banner.html','w').write(banner);open('avatar.html','w').write(avatar)
