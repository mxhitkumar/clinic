#!/usr/bin/env python3
"""Redraws assets/img/brand/share.jpg, the link preview picture.

Needs Pillow (pip install pillow) and the Arial fonts that come with macOS.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
R=str(Path(__file__).resolve().parent.parent/'assets/img')+'/'
og=Image.new('RGBA',(1200,630),(30,42,94,255)); d=ImageDraw.Draw(og)
cut=Image.open(R+'doctor/dr-saurabh-singhal-cutout.webp').convert('RGBA')
p=cut.resize((520,int(520*cut.height/cut.width)),Image.LANCZOS); og.alpha_composite(p,(660,630-p.height))
F='/System/Library/Fonts/Supplemental/'
font=lambda s,b=False: ImageFont.truetype(F+('Arial Bold.ttf' if b else 'Arial.ttf'),s)
for y,t,f,c in ((50,'K.L. Dental',font(68,True),'white'),(148,'Dr. Saurabh Singhal',font(48,True),(247,223,140)),
                (212,'BDS, FAOI, MAOI',font(30),'white'),(280,'ECHS empanelled, NABH accredited',font(32),'white'),
                (326,'Dental clinic in Charkhi Dadri',font(32),'white'),(372,'+91 87089 17519',font(32,True),'white')):
    d.text((70,y),t,font=f,fill=c)
d.rounded_rectangle((70,435,330,595),24,fill='white')
for n,x in (('echs',90),('nabh',210)):
    l=Image.open(R+f'brand/{n}.png').convert('RGBA'); l.thumbnail((110,130)); og.alpha_composite(l,(x,515-l.height//2))
og.convert('RGB').save(R+'brand/share.jpg',quality=85,optimize=True)
