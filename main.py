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
circ(242,108,32,(255,232,150),None,1); circ(258,96,28,(38,52,96),None,1)  # crescent, clear of curtain
for x,y in [(96,92),(262,238),(96,238),(222,140)]: star(x,y,11,(255,240,170))
poly([(52,48),(104,48),(82,300),(52,300)],(244,120,110),INK,6)   # curtain, pulled aside
poly([(300,48),(268,48),(288,190),(300,300)],(244,120,110),INK,6)
for x in (66,84): line([(x,60),(x-8,288)],(214,86,80),5)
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
cookie(600,398,26); cookie(652,392,24)  # cookies heaped above the rim
line([(588,428),(588,524)],(255,255,255,190),10)  # glass shine
ell((508,512,584,550),(90,160,190),INK,7)  # lid off, flat beside jar
circ(546,524,9,(58,110,140),INK,4)        # lid knob
cookie(700,528,24); cookie(736,540,20)


# --- DOG: huge, centre-left, standing proud, acting as accomplice ---
# tail wagging: smooth curve up behind body, motion arcs at the tip
for dx in (0,34): arc((6+dx,540,140+dx,676),105,235,(190,130,76),7)
_tp2=[(216,768),(150,742),(104,696),(82,632)]
line(_tp2,INK,56); line(_tp2,(232,170,96),42)
circ(80,624,32,(255,244,220),INK,7)  # cream tail tip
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
# (torch arm is drawn after the head, low on the left, beam passing
#  under the chin so it never washes over the dog's face)
# loot sack held open under the raccoon: tied neck, bulging belly
ell((566,876,800,916),(0,0,0,60),None,1)   # floor shadow
ell((576,640,792,896),(150,104,66),INK,8)
ell((614,706,754,864),(168,120,78),None,1)
ell((592,604,776,674),(186,140,92),INK,8)  # folded rim
ell((618,618,750,658),(74,46,30),None,1)   # dark opening
cookie(654,626,26); cookie(712,620,24)
arc((626,764,742,862),20,160,(120,82,50),6)  # sack seam
rrect((642,730,714,796),10,(196,150,96),INK,5)  # stitched patch
for x in range(654,710,16): line([(x,730),(x,742)],INK,4); line([(x,784),(x,796)],INK,4)
# dog's right arm drawn OVER the sack so the grip actually connects
line([(500,612),(596,656)],INK,64); line([(500,612),(596,656)],(244,186,108),50)
circ(602,660,38,(255,244,220),INK,8)  # paw gripping sack rim
for dx in (-18,0,18): line([(602+dx,638),(602+dx,664)],INK,5)
# head: big, tilted up toward raccoon, beaming
ell((196,196,548,540),(244,186,108),INK,9)
# floppy ears
ell((158,268,278,512),(150,92,52),INK,8)
ell((466,268,586,512),(150,92,52),INK,8)
ell((192,348,240,470),(176,112,66),None,1)
# muzzle
ell((280,356,492,520),(255,240,214),INK,7)
# nose: wide flat oval with nostrils (not a round "eye"), small shine
ell((340,362,432,416),(58,38,28),INK,5)
ell((360,384,382,400),(30,20,16),None,1); ell((392,384,414,400),(30,20,16),None,1)
ell((352,368,380,380),(255,255,255,170),None,1)
line([(386,414),(386,438)],INK,6)  # philtrum down to the grin
# wide happy open grin, tongue lolling out below the chin line
d.pieslice(box(302,404,472,548),8,172,fill=(140,52,52),outline=INK,width=sc(7))
ell((392,468,472,574),(244,120,140),INK,7)        # tongue
line([(432,496),(434,550)],(200,80,100),5)
rrect((330,452,362,486),6,(255,255,255),INK,4); rrect((364,452,396,486),6,(255,255,255),INK,4)
# eyes OPEN, pupils up-right watching the raccoon; brows raised in delight
for cx in (306,446):
    ell((cx-38,288,cx+38,360),(255,255,255),INK,7)
    circ(cx+14,312,17,(58,38,28),None,1)
    circ(cx+20,305,6,(255,255,255),None,1)
arc((256,252,356,312),205,325,INK,10); arc((396,252,496,312),215,335,INK,10)
# rosy cheeks, freckles
ell((232,398,312,452),(244,150,130,170),None,1); ell((452,398,524,452),(244,150,130,170),None,1)
# guard cap, tilted, star badge (no letters) + collar with star tag
poly([(252,238),(300,138),(470,138),(512,238)],(58,92,150),INK,8)
ell((228,222,540,272),(44,72,122),INK,8)           # brim
star(386,186,30)
# collar: thick curved band hugging the neck below the chin, star tag
arc((258,462,496,644),22,158,(214,64,64),36)
arc((258,462,496,644),22,158,INK,5)
arc((276,486,478,620),22,158,INK,5)
line([(376,592),(376,612)],INK,6)
star(376,634,25)  # tag
# hearts of pure pride floating by head
heart(596,250,22); heart(560,160,16,(244,150,170))
# ONE flashlight, held low-left, beam passing under the chin and
# spotlighting the raccoon on the counter (guard dog helping the heist!)
poly([(372,614),(716,372),(780,504),(390,658)],(255,230,120,98),None,1)
line([(372,614),(716,372)],(255,205,80,150),5); line([(390,658),(780,504)],(255,205,80,150),5)
ell((688,330,856,520),(255,240,170,66),None,1)  # spotlight pool on raccoon
line([(232,644),(282,694)],INK,58); line([(232,644),(282,694)],(244,186,108),44)
poly([(212,714),(298,628),(344,674),(258,760)],(70,80,96),INK,7)    # torch body in front of belly
poly([(298,628),(344,674),(386,638),(342,592)],(255,205,60),INK,7) # torch head, clear of collar
circ(364,632,16,(255,248,200),INK,5)                               # lens
circ(250,718,42,(255,244,220),INK,8)                               # paw gripping torch
for dx in (-19,0,19): line([(250+dx,696),(250+dx,726)],INK,5)
star(408,648,24)  # collar tag redrawn clear of the torch lens

# --- RACCOON: tiny, on counter, cheeks stuffed, arms full, smug wink ---
# striped tail curling up BEHIND the body, thinner so it can't read as an arm
_tp=[(868,528),(938,522),(970,472),(966,408)]
line(_tp,INK,52); line(_tp,(150,150,162),38)
for a,b in [(_tp[1],_tp[2]),(_tp[2],_tp[3])]: line([a,b],(70,70,84),38)
circ(965,400,23,(70,70,84),INK,6)
# body sitting on the counter edge, pale belly
ell((742,392,892,562),(150,150,162),INK,8)
ell((786,456,862,554),(232,232,238),INK,5)
# both feet dangling over the counter edge, soles toward viewer
for cx in (776,852):
    line([(cx,536),(cx,584)],INK,44); line([(cx,536),(cx,584)],(150,150,162),32)
    ell((cx-34,578,cx+34,622),(90,90,104),INK,6)
    ell((cx-18,590,cx+18,612),(196,196,208),None,1)  # sole pad
# left arm stretched out, dropping a cookie toward the sack below
line([(772,470),(706,548)],INK,48); line([(772,470),(706,548)],(150,150,162),36)
circ(700,556,23,(90,90,104),INK,6)  # open paw, just let go
for x,y in [(694,570),(688,580)]: circ(x,y,4,(150,96,52),None,1)  # dotted drop trail
cookie(682,594,20)                  # mid-air, just above the sack rim
# right arm hugging one big cookie against its belly
cookie(820,512,31)
line([(868,462),(838,500)],INK,46); line([(868,462),(838,500)],(150,150,162),34)
circ(834,508,21,(90,90,104),INK,6)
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
