#!/usr/bin/env python3
# python3 build.py -> index.html  (ユリア式 / eatmap方式の地図。写真クレジットは下部)
import html
URL="https://yukitchy.github.io/lance-family-tour/"
OG="ogp/ogp-meiji-1204c.jpg"   # ← 採用案に差し替える1行（ogp/ogp-a〜e.jpg）
PAY="https://buy.stripe.com/8x28wQe3N9791zU7tjcjS0s"
def gm(q): return "https://www.google.com/maps/search/?api=1&query="+q.replace(" ","+")
PIN='<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z" fill="#D9342B"/><circle cx="12" cy="10" r="2.8" fill="#fff"/></svg>'
CLOCK='<svg viewBox="0 0 16 16" width="12" height="12" aria-hidden="true"><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 4.5V8l2.5 1.8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
# n, tag, name, img, hours, text, maps query, sketch tip(x,y), card centre x, card top y
P=[
(1,"Meeting point","Harajuku Station","station-food1204.jpg",None,"Our starting point. Come out of the <b>East Exit</b>, on the Omotesando side, and look for me by the exit. Please do not use the Takeshita Exit, it is on the other side of the station.","JR Harajuku Station East Exit",(400,372),395,196),
(2,"Shrine","Meiji Jingu","meiji-food1204.jpg","5:40 to 17:20 (March)","A big forest in the middle of the city, with a wide gravel path and tall wooden gates. Quiet and cool, and a good place to walk slowly.","Meiji Jingu",(262,300),140,100),
(3,"Street","Takeshita Street","takeshita-food1204.jpg",None,"A short, busy lane of crepes, sweets, toys and fashion. Everyone walks it at their own speed.","Takeshita Street Harajuku",(540,310),620,80),
(6,"Cat cafe","Cat Cafe MOCHA Harajuku","mocha-food1204.jpg","10:00 to 21:00","Cats of many kinds, right in front of the station. You pay by time and can play, pet gently and rest. Children can come in from age 3 with an adult.","Cat Cafe MOCHA Harajuku",(482,432),620,390),
(5,"Shopping","Shibuya PARCO","parco-food1204.jpg","11:00 to 21:00 (shops)","A fashion and pop-culture building with a floor of game and character shops.","Shibuya PARCO",(440,690),290,560),
(4,"Crossing","Shibuya Crossing","crossing-food1204.jpg",None,"The famous crossing, with people coming from every side at once. We cross it together, and you can take photos from the side.","Shibuya Scramble Crossing",(520,800),600,830),
]
F=[
(7,"Tonkatsu","Maisen Aoyama","maisen-food1204.jpg","11:00 to 22:00","Maisen Aoyama Honten",(600,560),640,625),
(8,"Sushi","Uobei Shibuya","uobei-food1204.jpg","11:00 to 23:00","Uobei Shibuya Dogenzaka",(330,810),170,800),
]
CW,CH=150,116
SHORT={'Cat Cafe MOCHA Harajuku':'Cat Cafe MOCHA','Shibuya Crossing':'Shibuya Crossing','Harajuku Station':'Harajuku Stn'}
def card_svg(n,name,img,tip,cx,top,red=False):
    x=cx-CW//2; y=top; col="#D9342B" if red else "#121212"
    # tail: from nearest card-edge point to tip
    bx=min(max(tip[0],x+14),x+CW-14); by=y+CH if tip[1]>y+CH else (y if tip[1]<y else y+CH//2)
    if tip[1]>y+CH: poly=f"{bx-9},{by} {bx+9},{by} {tip[0]},{tip[1]}"
    elif tip[1]<y: poly=f"{bx-9},{by} {bx+9},{by} {tip[0]},{tip[1]}"
    else:
        bx=x if tip[0]<x else x+CW; poly=f"{bx},{y+CH//2-9} {bx},{y+CH//2+9} {tip[0]},{tip[1]}"
    return (f'<a class="pin" href="#p{n}" data-n="{n}"><polygon points="{poly}" fill="{col}"/><circle cx="{tip[0]}" cy="{tip[1]}" r="6" fill="#fff" stroke="{col}" stroke-width="3"/>'
      f'<rect x="{x-3}" y="{y-3}" width="{CW+6}" height="{CH+6}" fill="#fff"/><rect x="{x}" y="{y}" width="{CW}" height="26" fill="{col}"/>'
      f'<text x="{x+8}" y="{y+19}" font-size="17" font-weight="900" fill="#fff">{n:02d}</text><text x="{x+CW-8}" y="{y+18}" text-anchor="end" font-size="10.5" font-weight="800" fill="#fff">{html.escape(SHORT.get(name,name))}</text>'
      f'<image href="img/{img}" x="{x}" y="{y+26}" width="{CW}" height="{CH-26}" preserveAspectRatio="xMidYMid slice"/></a>')
base='''<svg id="map" viewBox="0 0 760 1000" role="img" aria-label="Simple sketch map of Harajuku and Shibuya"><title>Simple sketch map of Harajuku and Shibuya</title>
<rect width="760" height="1000" fill="#F1EFEA"/>
<path d="M0 0H350L330 120 355 260 310 400 270 520 300 640 250 780 280 1000H0Z" fill="#CFE0C3"/>
<text x="40" y="60" font-size="15" font-weight="800" fill="#6F8F62" letter-spacing="2">YOYOGI PARK</text>
<path d="M170 400Q250 450 345 420L330 330 280 300 190 330Z" fill="#B7D3A8"/>
<text x="100" y="455" font-size="13" font-weight="800" fill="#5F8052" letter-spacing="2">MEIJI JINGU FOREST</text>
<path d="M395 0L405 250 400 340Q420 520 520 650L640 1000" fill="none" stroke="#121212" stroke-width="7" stroke-dasharray="22 8"/>
<text transform="translate(418 25) rotate(90)" font-size="13" font-weight="800" fill="#121212" letter-spacing="2">JR YAMANOTE</text>
<g stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round"><path d="M360 380L760 330"/><path d="M0 700L560 640"/><path d="M380 880L760 800"/><path d="M520 250L610 520"/></g>
<g font-size="12" font-weight="800" fill="#8c877d" letter-spacing="2"><text x="640" y="355">OMOTESANDO</text><text x="560" y="632">MIYASHITA / DOGENZAKA</text></g>
<text x="520" y="228" font-size="12" font-weight="800" fill="#8c877d" letter-spacing="2" transform="rotate(68 520 228)">TAKESHITA ST</text>
'''
pins=''.join(card_svg(p[0],p[2],p[3],p[7],p[8],p[9]) for p in P)+''.join(card_svg(p[0],p[2],p[3],p[6],p[7],p[8],True) for p in F)
mapsvg=base+pins+'<text x="20" y="988" font-size="12" font-weight="700" fill="#5D5A54">Sketch map, not to scale. Red pins are lunch ideas.</text></svg>'

def card(p):
    n,tag,name,img,hours,tx,q=p[:7]
    hr=f'<span class="hr">{CLOCK}{hours}</span>' if hours else ''
    return (f'<article class="card" id="p{n}"><div class="phw"><img class="ph" src="img/{img}" alt="{html.escape(name)}"><a class="gm" href="{gm(q)}" aria-label="Open {html.escape(name)} in Google Maps">{PIN}</a><b class="no">{n:02d}</b></div>'
            f'<div class="nm"><h3>{name}</h3>{hr}</div><span class="genre">{tag}</span><p class="tx">{tx}</p></article>')
def ftile(p):
    n,tag,name,img,hours,q=p[:6]
    return f'<a class="ft" id="p{n}" href="{gm(q)}"><img src="img/{img}" alt="{html.escape(name)}"><span class="ftt">{tag}</span><span class="ftn">{name}</span><span class="tc">{CLOCK}{hours}</span></a>'
cards=''.join(card(p) for p in P)
aki=card((9,"If there is energy left","Akihabara","akiba-food1204.jpg",None,"Anime, games and electronics, about 25 minutes by train from Shibuya. Only if everyone still wants more. We decide on the day.","Akihabara Electric Town",0,0,0))
css=open('style.css').read()
title="Tokyo day for Brandon and Stacey"
desc="A private day in Harajuku and Shibuya on 31 March 2027: Meiji Jingu, Takeshita Street, Shibuya Crossing, PARCO and a cat cafe."
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{title}</title><meta name="robots" content="noindex,nofollow">
<meta name="description" content="{desc}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Tokyo day with Yuuki"><meta property="og:title" content="{title}"><meta property="og:description" content="Harajuku, Meiji Jingu, Shibuya and a cat cafe. 31 March 2027."><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}{OG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{URL}{OG}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 64 64%22%3E%3Crect width=%2264%22 height=%2264%22 fill=%22%23D9342B%22/%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Noto+Sans+JP:wght@500;700;900&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<div class="col"><div class="top"><span>GUEST GUIDE</span><span>HARAJUKU &middot; SHIBUYA</span></div>
<h1>A day in <em>Harajuku</em> and Shibuya</h1></div>
<div class="col" style="padding:0"><div class="collage"><img class="c1" src="img/meiji-hero-food1204.jpg" alt="Wooden torii gate at Meiji Jingu"><img class="c2" src="img/takeshita-hero-food1204.jpg" alt="Shoppers on Takeshita Street"><img class="c3" src="img/crossing-hero-food1204.jpg" alt="Shibuya Crossing"></div></div>
<div class="col"><div class="kD">
<div class="r"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-4 3-6 7-6s7 2 7 6"/></svg><div><b>Brandon and Stacey, and the whole family.</b><small>Six of us, including Lance.</small></div></div>
<div class="r"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/></svg><div><b>Wednesday 31 March 2027</b><small>9:00 to 15:00 (six hours).</small></div></div>
<div class="r"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></svg><div><b>9:00 at JR Harajuku Station, East Exit</b><small>Omotesando side. Not the Takeshita Exit.</small></div></div>
<div class="r"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h12M13 7l5 5-5 5"/></svg><div><b>Meiji Jingu</b><small>A quiet forest walk to start the day.</small></div></div>
<div class="r"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/></svg><div><b>Takeshita Street, Shibuya Crossing, PARCO, a cat cafe and lunch</b><small>If everyone still has energy, we can go on to Akihabara.</small></div></div>
</div>
<div class="maphd"><h2 class="map">The map</h2></div><p class="gp">Tap a pin to see the place. The numbers match the cards below and do not show an order.</p>{mapsvg}
<div class="bar"><h2>PLACES</h2><span>6 + 1</span></div><p class="gp">Tap the pin on a photo to open Google Maps.</p>
{cards}{aki}
<div class="bar r"><h2>LUNCH IDEAS</h2><span>PICK ON THE DAY</span></div><p class="gp">Tap a tile to open it in Google Maps. We choose together, depending on where we are and how hungry everyone is. Tell me about any allergies beforehand.</p>
<div class="fwall">{''.join(ftile(p) for p in F)}</div></div>
<section class="pay" id="price"><div class="col"><h2>Price</h2><p class="amt">&yen;60,000</p><p class="sub">for the whole group (up to 6 people), tax included. Guide fee only.</p>
<div class="two"><div><h3>Included</h3><ul><li>Yuuki as your private guide for six hours</li><li>The route, the timing and every change on the day</li><li>Help with trains, tickets, ordering and photos</li></ul></div>
<div><h3>Not included</h3><ul><li>Train and subway fares</li><li>Food and drinks</li><li>Entrance fees (for example the cat cafe, which charges by the minute for each person)</li></ul></div></div>
<a class="btn big" href="{PAY}">Pay &yen;60,000 by card <i>&rarr;</i></a>
<h3 class="cp">Cancellation</h3><ul class="cx"><li><b>7 days or more before:</b> full refund</li><li><b>3 to 6 days before:</b> 50% refund</li><li><b>2 days or less, or no-show:</b> no refund</li></ul></div></section>
<details class="crd"><summary>Photo credits and sources</summary><p class="cr">Photos from Wikimedia Commons: Rs1421 (Meiji Jingu gate, CC BY-SA 3.0), Syced (Takeshita Street crepes, CC0), 組曲師 (Shibuya Crossing, CC BY 4.0), Dick Thomas Johnson (Harajuku Station, CC BY 2.0), Guilhem Vellut (Meiji Jingu, CC BY 2.0), Joe Mabel (Takeshita Street, CC BY-SA 3.0), Jakub Hałun (Shibuya Crossing crowd, CC BY 4.0), 江戸村のとくぞう / Tokuzo in Edomura (Shibuya PARCO, CC BY-SA 4.0), KoZ (Maisen tonkatsu, CC BY-SA 4.0, taken at the Daimaru Tokyo branch), bryan... (Uobei Shibuya Dogenzaka, CC BY-SA 2.0), Ken OHYAMA (Akihabara, CC BY-SA 2.0). The cat cafe photo is from the shop’s own website (catmocha.jp), used to show the shop and its cats. Opening hours: Meiji Jingu and Cat Cafe MOCHA and Maisen from their official sites, Uobei from the official Genki Sushi Group store page, PARCO from the Shibuya PARCO English site. Hours can change, so I check again before the day. The map is a simple sketch, not to scale.</p></details>
<script>
(function(){{var coarse=matchMedia('(pointer:coarse)').matches;
document.querySelectorAll('.pin').forEach(function(a){{a.addEventListener('click',function(ev){{ev.preventDefault();var c=document.getElementById('p'+a.dataset.n);if(!c)return;c.scrollIntoView({{behavior:'smooth',block:'start'}});c.classList.add('hit');setTimeout(function(){{c.classList.remove('hit')}},1600)}})}});}})();
</script></body></html>'''
open('index.html','w').write(page);print('built',len(page))
