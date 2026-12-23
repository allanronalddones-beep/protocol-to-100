import re,sys
# Reuses the drawing helpers from the YouTube banner source.
src=open('source/banner_art.py').read()
g={};exec(src.split("def ic(")[0],g)
t,s,c,IC=g['tree'],g['stone'],g['cloud'],g['IC'];G1,G2,G3='#8CBF4B','#3F9457','#1C6B4C'
scene=f'''<svg class="scene" viewBox="0 0 2560 1440" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">
<circle cx="1280" cy="860" r="760" fill="#FFCF4A"/><circle cx="1280" cy="860" r="560" fill="#FFD866"/><circle cx="1280" cy="860" r="370" fill="#FFE59A"/>
{c(210,270,1.2)}{c(2370,300,1.25)}
<path d="M0 760C180 650 400 690 620 780C860 845 1700 845 1960 780C2180 690 2380 640 2560 690V1440H0Z" fill="{G1}"/>
{t(90,752,.95,G2)}{t(205,725,.7,G3)}{t(2440,690,.95,G2)}{t(2535,715,.7,G3)}
<path d="M0 900C300 790 560 860 900 910S1700 940 2050 850 2420 790 2560 810V1440H0Z" fill="{G2}"/>
{t(465,868,.62,G3)}{t(2085,862,.62,G3)}
<path d="M700 1440C760 1290 1500 1270 1720 1140C1900 1030 1960 960 2180 905C2290 872 2330 850 2335 799L2352 798C2362 850 2340 895 2240 925C2080 985 2060 1060 1960 1170C1820 1320 1400 1330 1330 1440Z" fill="#FFE59A"/>
{s(340,872,60,1.05)}{s(2210,872,90,1.0)}
<path d="M0 1200C420 1080 700 1190 960 1440H0Z" fill="{G3}"/><path d="M1500 1440C1800 1280 2200 1130 2560 1150V1440Z" fill="{G3}"/>
{t(190,1165,1.9,G1)}{t(420,1180,1.3,"#F08A24")}{t(2380,1180,1.9,G1)}{t(2160,1230,1.2,"#F08A24")}
</svg>'''.replace('font-family="F"','font-family="Fredoka"')
P=[('positivity','Positivity','#F08A24','sun'),('fitness','Fitness','#E8472B','bell'),('healthy-eating','Healthy Eating','#3F9457','apple'),('relationships','Relationships','#1F7A8C','people')]
sym='<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+''.join(f'<symbol id="i-{i}" viewBox="-50 -50 100 100"><circle r="50" fill="{c}"/>{IC[k]}</symbol>' for i,n,c,k in P)+'</svg>'
use=lambda i:f'<svg class="ic" aria-hidden="true"><use href="#i-{i}"/></svg>'
h=open('source/page.html').read()
h=h.replace('@@SCENE@@',scene).replace('@@SYM@@',sym).replace('@@ZERO@@',g['zero']().replace('class=z','class="z" aria-hidden="true"'))
h=h.replace('@@PILLS@@',''.join(f'<a class="pill" href="#{i}">{use(i)}{n}</a>' for i,n,c,k in P))
h=h.replace('@@RADIOS@@',''.join(f'<label class="pick"><input type="radio" name="pillar" id="p-{i}" value="{i}" required><span>{use(i)}{n}</span></label>' for i,n,c,k in P))
open('index.html','w').write(h)
