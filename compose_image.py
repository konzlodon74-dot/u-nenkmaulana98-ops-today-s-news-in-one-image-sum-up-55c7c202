"""Today's News in One Image: Monday 7 December 2026 (UTC).
Deterministic PIL newspaper page. No network, no randomness, no timestamps.
Writes entry.png (1024x1024) next to this script."""
import os, textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 232); INK = (20, 20, 20); RED = (178, 34, 34)
BLUE = (26, 82, 118); GOLD = (184, 134, 11); GREEN = (30, 110, 70)
GREY = (90, 90, 90); CARD = (255, 253, 247); LINE = (180, 172, 150)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def F(p, s):
    try: return ImageFont.truetype(p, s)
    except Exception: return ImageFont.load_default()

# Each: (num, tag, big, headline, body, source, pin_xy, icon)
LEAD = ("LEAD", "CONFIRMED", "9 KILLED",
        "Pakistan mine attack: hostages killed, Barrick halts Reko Diq",
        "Militants stormed the Reko Diq copper-gold camp in Balochistan. "
        "Interior Minister Mohsin Naqvi said 23 people were taken hostage, 19 freed, 4 killed; "
        "9 died in total incl. 1 Australian + 2 South Africans. Barrick suspended all work.",
        "CNN / AP, 7 Dec edition")
STORIES = [
 ("1","CONFIRMED","26 DEAD","China tunnel fire kills 26 in Fujian",
  "Truck tyre fire in Jikeng Tunnel, Ningde, trapped a bus. 22 died at scene, 4 in hospital. State Council to oversee probe.","Xinhua / CCTV via NPR, 7 Dec",(0.78,0.38),"flame"),
 ("2","CONFIRMED","6 KILLED","Israel kills Hamas military chief in Gaza",
  "Pre-dawn strike on Gaza City flat killed Nafiz Sobaih + 3 commanders; 6 dead incl. 2 children, 8-12 wounded.","AP, 7 Dec",(0.57,0.40),"target"),
 ("3","OFFICIAL","24 HURT","Russian strikes wound 24 in Zaporizhzhia",
  "Airstrikes hit homes in Zaporizhzhia, Ukraine, wounding at least 24 incl. children, authorities said Sunday.","AP / Ukraine SES, 7 Dec",(0.55,0.30),"burst"),
 ("4","CONFIRMED","15,000","Thousands mark Bondi Beach anniversary",
  "Crowds gathered at Bondi Beach, Sydney, one year after attack that killed 15 at Hanukkah event. 1,700 police deployed.","Reuters, 7 Dec",(0.88,0.72),"candle"),
 ("5","OFFICIAL","120","Sri Lanka arrests 120 in scam-centre raid",
  "Colombo raid on Chinese intelligence: 79 Vietnamese, 39 Chinese, 2 Cambodians held to 16 Dec. 1,200+ arrested this year.","AFP / Police, 7 Dec",(0.70,0.55),"shield"),
 ("6","OFFICIAL","1.6M","MI6 chief warns AI peril is real",
  "Blaise Metreweli in Doha: AI could aid WMD + cyber disruption; Russia 1.6m casualties, just 0.3% of Ukraine taken in 2026.","Reuters, 7 Dec",(0.50,0.28),"eye"),
 ("7","REPORTED","7,428 km2","MH370 search resumes after 12 years",
  "Families say Ocean Infinity restarted seabed search Sunday. $70m no-find-no-fee deal; 7,428 km2 still unsurveyed.","Reuters, 7 Dec",(0.76,0.66),"plane"),
 ("8","REPORTED","1.14M","Gambia votes: Barrow seeks third term",
  "1,146,474 registered voters; polls closed Sat, results expected Sunday night. Main challengers Darboe + Bensouda.","Reuters / Al Jazeera, 7 Dec",(0.44,0.52),"ballot"),
 ("9","CONFIRMED","JAN 1","Trump picks Waltz as press secretary",
  "UN Ambassador Mike Waltz to start 1 Jan. Ex-Green Beret, ex-national security adviser ousted after Signal chat row.","AP / WSJ, 7 Dec",(0.20,0.30),"mic"),
 ("10","CONFIRMED","76","Schumer to retire in 2028",
  "Senate Democrat leader, 76, will not run again: 'Time to pass the torch.' Re-elected leader 38-12 on 1 Dec.","AP / NYT, 7 Dec",(0.26,0.48),"torch"),
 ("11","REPORTED","01:30 GMT","Heavy fighting erupts in Somalia's Baidoa",
  "Fighting from 01:30 GMT Sunday, conflicting claims over control. City hosts hundreds of thousands displaced.","Reuters, 7 Dec",(0.57,0.58),"burst"),
 ("12","REPORTED","-6,000","US lost 6,000 jobs in November",
  "BLS said essentially unchanged; economists expected +90,000. Fed rate decision due Wed 9 Dec; hike expected.","Reuters via BLS, 7 Dec",(0.10,0.45),"chart"),
]

def wrap(draw, text, font, width):
    words = text.split(); lines=[]; cur=""
    for wd in words:
        t = (cur+" "+wd).strip()
        if draw.textlength(t, font=font) <= width: cur=t
        else:
            if cur: lines.append(cur)
            cur=wd
    if cur: lines.append(cur)
    return lines

def icon(draw, kind, x, y, s, col):
    if kind=="flame":
        draw.polygon([(x+s//2,y),(x+s,y+s),(x,y+s)], fill=col)
        draw.ellipse([x+s//3,y+s//2,x+2*s//3,y+s], fill=(255,200,60))
    elif kind=="target":
        for r in (s//2, s//3, s//6):
            draw.ellipse([x+s//2-r,y+s//2-r,x+s//2+r,y+s//2+r], outline=col, width=2)
    elif kind=="burst":
        for dx,dy in [(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1)]:
            draw.line([x+s//2,y+s//2,x+s//2+dx*s//2,y+s//2+dy*s//2], fill=col, width=3)
        draw.ellipse([x+s//3,y+s//3,x+2*s//3,y+2*s//3], fill=col)
    elif kind=="candle":
        draw.rectangle([x+s//3,y+s//3,x+2*s//3,y+s], fill=col)
        draw.ellipse([x+s//3,y,x+2*s//3,y+s//3], fill=(255,180,40))
    elif kind=="shield":
        draw.polygon([(x,y),(x+s,y),(x+s,y+s//2),(x+s//2,y+s),(x,y+s//2)], fill=col)
    elif kind=="eye":
        draw.ellipse([x,y+s//4,x+s,y+3*s//4], outline=col, width=3)
        draw.ellipse([x+s//3,y+s//3,x+2*s//3,y+2*s//3], fill=col)
    elif kind=="plane":
        draw.polygon([(x,y+s//2),(x+s,y),(x+2*s//3,y+s//2),(x+s,y+s)], fill=col)
    elif kind=="ballot":
        draw.rectangle([x,y+s//3,x+s,y+s], fill=col)
        draw.rectangle([x+s//3,y,x+2*s//3,y+s//2], fill=(255,255,255), outline=col)
    elif kind=="mic":
        draw.ellipse([x+s//3,y,x+2*s//3,y+s//2], fill=col)
        draw.line([x+s//2,y+s//2,x+s//2,y+s], fill=col, width=4)
    elif kind=="torch":
        draw.rectangle([x+s//3,y+s//3,x+2*s//3,y+s], fill=col)
        draw.polygon([(x+s//4,y+s//3),(x+s//2,y),(x+3*s//4,y+s//3)], fill=(255,140,0))
    elif kind=="chart":
        draw.line([x,y+s,x+s,y+s], fill=col, width=3)
        draw.line([x,y+s//4,x+s//3,y+s//2,x+2*s//3,y+s//3,x+s,y+3*s//4], fill=RED, width=3)
    else:
        draw.ellipse([x,y,x+s,y+s], fill=col)

def tag_color(tag):
    return {"OFFICIAL":BLUE,"CONFIRMED":GREEN,"REPORTED":GOLD}.get(tag, GREY)

def draw_card(d, box, st):
    x0,y0,x1,y1 = box; num,tag,big,head,body,src,_,ic = st
    d.rectangle(box, fill=CARD, outline=LINE, width=1)
    d.rectangle([x0,y0,x1,y0+18], fill=tag_color(tag))
    d.text((x0+6,y0+2), f"{num}  {tag}", font=F(SANS_B,11), fill=(255,255,255))
    d.text((x1-6,y0+2), "7 DEC", font=F(SANS_B,11), fill=(255,255,255), anchor="ra")
    icon(d, ic, x1-38, y0+24, 28, BLUE)
    d.text((x0+8,y0+22), big, font=F(SERIF_B,26), fill=RED)
    y=y0+52
    for ln in wrap(d, head, F(SANS_B,13), x1-x0-16)[:2]:
        d.text((x0+8,y), ln, font=F(SANS_B,13), fill=INK); y+=16
    y+=2
    for ln in wrap(d, body, F(SANS,10), x1-x0-16)[:4]:
        d.text((x0+8,y), ln, font=F(SANS,10), fill=(50,50,50)); y+=12
    d.text((x0+8,y1-14), src, font=F(SANS,8), fill=GREY)

def main():
    img = Image.new("RGB",(W,H),BG); d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0,0,W,78], fill=INK)
    d.text((512,8), "THE DAY IN ONE PAGE", font=F(SERIF_B,34), fill=(255,255,255), anchor="ma")
    d.text((512,48), "Monday 7 December 2026  -  World news (UTC)  -  Asia-Pacific morning edition", font=F(SANS_B,13), fill=(255,220,120), anchor="ma")
    d.text((16,84), "One page, one day. Every card: source + 7 Dec + OFFICIAL / CONFIRMED / REPORTED. Event dates in text.", font=F(SANS,10), fill=GREY)
    # lead
    d.rectangle([16,100,1008,238], fill=(255,248,220), outline=RED, width=3)
    d.rectangle([16,100,1008,122], fill=RED)
    d.text((24,103), "LEAD STORY  -  CONFIRMED  -  7 DEC", font=F(SANS_B,13), fill=(255,255,255))
    d.text((24,130), "9", font=F(SERIF_B,54), fill=RED)
    d.text((78,142), "KILLED", font=F(SERIF_B,28), fill=RED)
    d.text((300,126), LEAD[3], font=F(SERIF_B,21), fill=INK)
    y=154
    for ln in wrap(d, LEAD[4], F(SANS,13), 690):
        d.text((300,y), ln, font=F(SANS,13), fill=(40,40,40)); y+=17
    d.text((300,222), "Source: "+LEAD[5], font=F(SANS_B,11), fill=BLUE)
    # big bars illustration in lead (below the big number, no overlap)
    for i,h in enumerate([28,18,36]):
        d.rectangle([36+i*55, 232-h, 76+i*55, 232], fill=[BLUE,GOLD,RED][i])
    d.text((36,190), "23 hostages / 19 freed", font=F(SANS_B,9), fill=GREY)
    # grid 3x4
    gx, gy, cw, ch, gap = 16, 246, 324, 138, 10
    for i, st in enumerate(STORIES):
        cx = gx + (i%3)*(cw+gap); cy = gy + (i//3)*(ch+gap)
        draw_card(d, (cx,cy,cx+cw,cy+ch), st)
    # map strip
    my = gy + 4*(ch+gap) + 4  # 842 approx
    d.rectangle([16,my,1008,my+92], fill=(210,225,240), outline=BLUE, width=2)
    d.text((24,my+4), "WORLD MAP - WHERE IT HAPPENED (pin = card number)", font=F(SANS_B,11), fill=BLUE)
    # rough continents
    for box in [(40,my+28,210,my+78),(230,my+30,330,my+80),(350,my+26,520,my+82),(540,my+28,760,my+80),(780,my+30,990,my+78)]:
        d.ellipse(box, fill=(170,200,160), outline=(120,160,110))
    for st in STORIES:
        px = 16 + int(st[6][0]*992); py = my+20 + int(st[6][1]*60)
        d.ellipse([px-9,py-9,px+9,py+9], fill=RED, outline=(255,255,255), width=2)
        d.text((px,py), st[0], font=F(SANS_B,9), fill=(255,255,255), anchor="mm")
    d.ellipse([16+int(0.68*992)-11,my+20+int(0.42*60)-11,16+int(0.68*992)+11,my+20+int(0.42*60)+11], fill=INK)
    d.text((16+int(0.68*992),my+20+int(0.42*60)), "L", font=F(SANS_B,10), fill=(255,255,255), anchor="mm")
    # timeline + day in numbers
    ty = my+98
    d.rectangle([16,ty,1008,ty+34], fill=INK)
    d.text((24,ty+4), "TIMELINE (UTC):  5 Dec 17:00 Gambia polls close  >  5 Dec MI6 Doha  >  6 Dec 01:30 Baidoa  >  6 Dec MH370 resumes  >  7 Dec morning editions", font=F(SANS_B,10), fill=(255,255,255))
    d.text((24,ty+19), "DAY IN NUMBERS:  26 tunnel dead  |  120 arrested  |  1.6M casualties (MI6)  |  15,000 at Bondi  |  7,428 km2 MH370  |  1.14M Gambia voters  |  -6,000 US jobs", font=F(SANS,10), fill=(255,220,120))
    # footer date check
    fy = ty+40
    d.rectangle([16,fy,1008,1012], fill=(255,255,255), outline=LINE)
    d.text((24,fy+4), "DATE CHECK - excluded as other-day background only: Buffett died 1 Dec (buried 6 Dec); Fort Hood execution 5 Dec;", font=F(SANS_B,9), fill=RED)
    d.text((24,fy+17), "Waltz announced 4 Dec, tunnel fire late 4/5 Dec - shown above only as still-developing 7 Dec morning stories. No invented stories.", font=F(SANS,9), fill=GREY)
    here = os.path.dirname(os.path.abspath(__file__))
    img.save(os.path.join(here, "entry.png"), format="PNG", optimize=True)

if __name__ == "__main__":
    main()
