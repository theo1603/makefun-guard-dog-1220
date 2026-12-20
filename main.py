#!/usr/bin/env python3
"""Wordless comedy image: a proud guard dog helps a raccoon raid snacks.
Deterministic Pillow drawing, no text anywhere. Writes /output/entry.png
(falls back to ./entry.png when /output is not writable)."""
import math, os
from PIL import Image, ImageDraw

S = 2  # supersample
W = H = 1024
def sc(v): return v * S
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def pts(p): return [(sc(x),sc(y)) for x,y in p]

INK=(58,38,28)
img=Image.new("RGB",(W*S,H*S),(255,238,205))
d=ImageDraw.Draw(img,"RGBA")

def ell(b,fill,outline=INK,w=7): d.ellipse(box(*b),fill=fill,outline=outline,width=sc(w))
def circ(cx,cy,r,fill,outline=INK,w=6): ell((cx-r,cy-r,cx+r,cy+r),fill,outline,w)
def poly(p,fill,outline=INK,w=7):
    d.polygon(pts(p),fill=fill)
    if outline: d.line(pts(p+[p[0]]),fill=outline,width=sc(w),joint="curve")
def line(p,fill=INK,w=8): d.line(pts(p),fill=fill,width=sc(w),joint="curve")
def rrect(b,r,fill,outline=INK,w=7): d.rounded_rectangle(box(*b),radius=sc(r),fill=fill,outline=outline,width=sc(w))
def arc(b,a0,a1,fill=INK,w=8): d.arc(box(*b),a0,a1,fill=fill,width=sc(w))
def star(cx,cy,r,fill=(255,205,60)):
    p=[]
    for i in range(10):
        rr=r if i%2==0 else r*0.45; a=-math.pi/2+i*math.pi/5
        p.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    poly(p,fill,INK,4)
def cookie(cx,cy,r,ang=0):
    circ(cx,cy,r,(222,164,92),INK,5)
    for dx,dy in [(-.4,-.2),(.25,-.45),(.45,.25),(-.15,.4),(.05,0)]:
        circ(cx+dx*r,cy+dy*r,max(3,r*.16),(92,52,30),None,1)
def heart(cx,cy,r,fill=(244,92,110)):
    ell((cx-r,cy-r*.7,cx,cy+r*.3),fill,None,1); ell((cx,cy-r*.7,cx+r,cy+r*.3),fill,None,1)
    poly([(cx-r*.92,cy),(cx+r*.92,cy),(cx,cy+r*1.25)],fill,None,1)

# --- kitchen: wall, tiles, window (night), floor ---
d.rectangle(box(0,0,1024,1024),fill=(255,238,205))
for x in range(0,1024,128): line([(x,0),(x,560)],(242,214,170),3)
for y in range(0,561,112): line([(0,y),(1024,y)],(242,214,170),3)
# window top-left with moon + stars (the intruder's entrance, curtain flapping)
rrect((52,48,300,300),18,(38,52,96),INK,9)
line([(176,48),(176,300)],INK,7); line([(52,174),(300,174)],INK,7)
circ(112,112,34,(255,232,150),None,1); circ(128,100,30,(38,52,96),None,1)
for x,y in [(230,90),(262,140),(222,232),(90,240)]: star(x,y,11,(255,240,170))
poly([(52,48),(128,48),(96,300),(52,300)],(244,120,110),INK,6)   # curtain
poly([(300,48),(252,48),(292,210),(300,300)],(244,120,110),INK,6)
# hanging pans / shelf top-right, simple
rrect((648,168,972,192),8,(146,96,62),INK,6)
for x,c,h in [(700,(120,190,200),74),(812,(244,150,90),92),(922,(150,205,150),66)]:
    rrect((x-36,168-h,x+36,168),12,c,INK,6); rrect((x-40,168-h-18,x+40,168-h+4),8,(90,64,44),INK,5)
# floor
d.rectangle(box(0,872,1024,1024),fill=(196,138,92))
for x in range(-200,1200,170): line([(x,1024),(x+110,872)],(172,112,72),5)
line([(0,872),(1024,872)],INK,7)
# rug
ell((120,900,900,1010),(214,92,86),INK,6); ell((210,922,810,992),(244,170,120),None,1)

# --- counter (right) with cabinets ---
rrect((470,548,1006,612),14,(146,96,62),INK,8)          # countertop slab
d.rectangle(box(492,612,984,880),fill=(96,150,156))
d.rectangle(box(492,612,984,880),outline=INK,width=sc(8))
for x in (656,820): line([(x,612),(x,880)],INK,6)
for cx in (574,738,902):
    rrect((cx-58,648,cx+58,820),12,(112,168,172),INK,5); circ(cx,700,10,(255,205,60),INK,4)
# snacks ON counter: big cookie jar tipped over, spilling toward raccoon
poly([(566,548),(566,404),(684,404),(684,548)],(190,228,235,200),INK,7)
ell((566,378,684,430),(215,242,248,220),INK,7)
for cx,cy,r in [(606,506,30),(652,472,28),(612,446,25),(656,522,23)]: cookie(cx,cy,r)
ell((520,500,600,548),(90,160,190),INK,7)  # lid rolled beside jar
cookie(700,528,24); cookie(736,540,20)
# milk bottle


# --- DOG: huge, centre-left, standing proud, acting as accomplice ---
# tail wagging (blur arcs + tail) behind body, left side
for dx in (0,36): arc((2+dx,566,138+dx,702),110,240,(190,130,76),7)
line([(210,760),(120,720),(72,640)],INK,58)
line([(210,760),(120,720),(72,640)],(232,170,96),44)
circ(70,632,34,(255,244,220),INK,7)  # tail tip
# hind legs / feet
poly([(238,760),(330,760),(322,918),(214,918)],(232,170,96),INK,8)
poly([(400,760),(492,760),(522,918),(420,918)],(232,170,96),INK,8)
ell((176,892,352,952),(255,244,220),INK,8); ell((396,892,572,952),(255,244,220),INK,8)
for x in (238,286,462,510): line([(x,906),(x,936)],INK,5)  # toes
# body (big round belly)
ell((168,430,560,830),(244,186,108),INK,9)
ell((252,540,486,810),(255,240,214),None,1)  # cream belly
# spots
ell((196,470,292,566),(196,124,70),None,1); ell((452,640,540,730),(196,124,70),None,1)
# left arm: thumbs-up to viewer (dopey pride) — arm out to left, paw up
poly([(232,556),(128,612),(104,556),(204,492)],(244,186,108),INK,8)
# flashlight beam toward raccoon (drawn first, translucent)
poly([(150,470),(742,330),(770,470),(176,540)],(255,236,150,110),None,1)
poly([(108,512),(168,448),(214,486),(154,556)],(70,80,96),INK,7)   # torch body
poly([(168,448),(214,486),(238,452),(196,414)],(255,205,60),INK,7) # torch head
circ(110,540,44,(255,244,220),INK,8)                       # paw gripping torch
for dx in (-20,0,20): line([(110+dx,516),(110+dx,548)],INK,5)
# right arm: reaching to counter holding open loot sack under raccoon
line([(492,596),(606,648)],(244,186,108),62)
# loot sack: round bulging belly, folded rim, cookies peeking
ell((576,632,792,892),(150,104,66),INK,8)
ell((612,700,756,862),(168,120,78),None,1)
ell((584,606,784,682),(186,140,92),INK,8)
ell((612,622,756,666),(74,46,30),None,1)  # dark opening
cookie(652,630,26); cookie(714,622,24)
arc((626,760,742,860),20,160,(120,82,50),6)  # sack seam
rrect((640,724,716,792),10,(196,150,96),INK,5)
for x in range(652,712,16): line([(x,724),(x,736)],INK,4); line([(x,780),(x,792)],INK,4)
circ(600,668,38,(255,244,220),INK,8)  # paw gripping sack rim
for dx in (-18,0,18): line([(600+dx,646),(600+dx,672)],INK,5)
# head: big, tilted up toward raccoon, beaming
ell((196,196,548,540),(244,186,108),INK,9)
# floppy ears
ell((158,268,278,512),(150,92,52),INK,8)
ell((466,268,586,512),(150,92,52),INK,8)
ell((192,348,240,470),(176,112,66),None,1)
# muzzle
ell((280,360,492,516),(255,240,214),INK,7)
ell((348,364,428,424),(58,38,28),None,1)          # nose
ell((364,374,398,394),(255,255,255,200),None,1)   # nose shine
# wide happy open grin, tongue lolling out the side
d.pieslice(box(298,392,474,556),0,180,fill=(140,52,52),outline=INK,width=sc(7))
ell((388,470,476,568),(244,120,140),INK,7)        # tongue lolling out
line([(432,494),(436,546)],(200,80,100),5)
rrect((338,466,370,500),6,(255,255,255),INK,4); rrect((372,466,404,500),6,(255,255,255),INK,4)
# eyes: squeezed happy arcs looking up-right + raised brows
arc((258,292,348,372),200,340,INK,11); arc((404,292,494,372),200,340,INK,11)
arc((252,262,354,322),205,320,INK,9);   arc((398,262,500,322),220,335,INK,9)
# rosy cheeks, freckles
ell((232,398,312,452),(244,150,130,170),None,1); ell((452,398,524,452),(244,150,130,170),None,1)
# guard cap, tilted, star badge (no letters) + collar with star tag
poly([(252,238),(300,138),(470,138),(512,238)],(58,92,150),INK,8)
ell((228,222,540,272),(44,72,122),INK,8)           # brim
star(386,186,30)
poly([(262,524),(492,524),(482,570),(274,570)],(214,64,64),INK,7)  # collar
star(330,572,24)
# hearts of pure pride floating by head
heart(596,250,22); heart(560,160,16,(244,150,170))
# flashlight held up front, beam spotlighting the raccoon (guard dog helping!)
poly([(228,428),(740,336),(766,452),(240,470)],(255,232,130,80),None,1)
line([(214,540),(140,486)],(244,186,108),54)
poly([(96,520),(158,440),(210,478),(148,562)],(70,80,96),INK,7)
poly([(158,440),(210,478),(240,434),(190,394)],(255,205,60),INK,7)
circ(214,436,17,(255,248,200),INK,5)
circ(118,534,42,(255,244,220),INK,8)
for dx in (-19,0,19): line([(118+dx,512),(118+dx,542)],INK,5)

# --- RACCOON: tiny, on counter, cheeks stuffed, arms full, smug wink ---
# striped tail curling up behind
_tp=[(880,520),(946,500),(972,438),(958,372),(922,326)]
line(_tp,INK,62); line(_tp,(140,140,152),48)
for a,b in [(_tp[1],_tp[2]),(_tp[3],_tp[4])]: line([a,b],(70,70,84),48)
circ(922,326,27,(70,70,84),INK,6)
# body leaning over counter edge toward sack
ell((742,392,892,560),(150,150,162),INK,8)
ell((782,452,862,552),(226,226,232),None,1)
# feet: one in the donut stack zone, one dangling off edge kicking
ell((730,528,806,566),(90,90,104),INK,6)
poly([(806,520),(852,560),(830,606),(786,566)],(150,150,162),INK,6)
ell((800,592,876,632),(90,90,104),INK,6)
# arm dropping a cookie into the sack (motion arc of cookies)
poly([(770,470),(700,560),(736,592),(800,512)],(150,150,162),INK,7)
circ(712,580,24,(90,90,104),INK,6)
cookie(676,612,22)  # mid-air, falling into sack
for x,y in [(700,556),(668,584)]: arc((x-16,y-16,x+16,y+16),90,270,(180,120,70),5)
# other arm hugging a pile of cookies to chest
poly([(852,460),(806,540),(852,566),(892,500)],(150,150,162),INK,7)
cookie(826,516,30); cookie(862,486,26)
line([(788,478),(716,566)],(150,150,162),44); circ(712,574,23,(90,90,104),INK,6)
line([(862,478),(838,540)],(150,150,162),42)
# head with mask, stuffed cheeks
circ(816,372,78,(168,168,180),INK,8)
poly([(762,312),(748,248),(806,282)],(120,120,132),INK,7)   # ears
poly([(856,300),(892,244),(902,316)],(120,120,132),INK,7)
poly([(766,300),(760,266),(790,284)],(244,170,180),None,1)
poly([(868,292),(886,262),(890,300)],(244,170,180),None,1)
# bulging stuffed cheeks
circ(752,404,40,(196,196,208),INK,6); circ(880,404,40,(196,196,208),INK,6)
cookie(742,428,20)  # cookie half-sticking out of cheek/mouth side
# mask band
poly([(740,344),(892,344),(884,404),(748,404)],(62,62,78),None,1)
# eyes: one wink (arc), one smug half-lid dot looking at viewer
arc((756,352,806,392),15,165,(255,255,255),9)
circ(852,372,13,(255,255,255),None,1); circ(852,374,7,(30,30,40),None,1)
line([(832,352),(874,358)],(255,255,255),7)  # smug lid
# muzzle + tiny nose + crumb grin
ell((784,392,852,448),(240,240,244),INK,5)
ell((804,396,834,420),(40,32,36),None,1)
arc((792,410,848,452),20,150,INK,6)
for x,y in [(780,452),(826,462),(856,446)]: circ(x,y,5,(222,164,92),None,1)  # crumbs
# tiny burglar sack slung on back, overflowing
cookie(918,500,24)
# sparkle of triumph
star(700,300,18,(255,205,60)); star(936,250,14,(255,205,60))

# crumbs trail on counter + floor (evidence everywhere, dog oblivious)
for x,y,r in [(520,600,7),(600,596,6),(700,602,7),(330,930,6),(620,940,7),(760,918,6)]:
    circ(x,y,r,(222,164,92),None,1)
cookie(560,592,18)

img=img.resize((W,H),Image.LANCZOS)
out="/output/entry.png"
try:
    os.makedirs("/output",exist_ok=True); img.save(out,optimize=True)
except OSError:
    img.save("entry.png",optimize=True)
