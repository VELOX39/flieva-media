"""Flieva daily carousel 2026-12-05: cost of moving, Canada Express Entry proof of funds."""
from PIL import Image, ImageDraw, ImageFont
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "d/2026-12-05"
os.makedirs(OUT, exist_ok=True)
NAVY = (11, 10, 30); VIOLET = (99, 102, 255); WHITE = (255, 255, 255); MUTED = (190, 192, 230)
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
AV = "d/flieva-avatar.png"
SRC = "Source: canada.ca Express Entry proof of funds"

SLIDES = [
    ("CANADA PR", "How much money do you need to move to Canada?", "The official Express Entry proof of funds amounts from canada.ca. Not an agent's number.", None),
    ("WHO NEEDS IT", "Federal Skilled Worker and Skilled Trades", "You must show funds if you apply through these two programs. Canadian Experience Class applicants don't, and neither do people authorised to work in Canada with a valid job offer.", SRC),
    ("THE AMOUNTS (CAD)", "Family of 1 to 3", "1 person: $15,263\n2 people: $19,001\n3 people: $23,360\n\nMinimum amounts in Canadian dollars, from the canada.ca table.", SRC),
    ("THE AMOUNTS (CAD)", "Family of 4 to 7+", "4 people: $28,362\n5 people: $32,168\n6 people: $36,280\n7 people: $40,392\nEach extra person: + $4,112", SRC),
    ("WATCH OUT", "Borrowed money doesn't count", "canada.ca says you can't borrow the money from another person. Equity in your house doesn't count either. Never pay anyone to \"show funds\" for you.", SRC),
    ("THE PROOF", "Official letters from your bank", "On the bank's letterhead, with its contact details, your name and your debts. For each account: number, date opened, current balance and the 6-month average.", SRC),
    ("TIMING", "Keep it there until you get your visa", "The money must be available when you apply and when your permanent resident visa is issued. Amounts change: check canada.ca before you apply.", SRC),
    ("FLIEVA", "Plan your move to Canada", "Official document checklists and jobs in Canada that mention visa sponsorship. Scam check is included in Flieva plans.", "App Store \u00b7 Google Play \u00b7 flieva.com"),
]

def wrap(d, text, font, width):
    out = []
    for para in text.split("\n"):
        words, line = para.split(" "), ""
        for w in words:
            t = (line + " " + w) if line else w
            if d.textlength(t, font=font) <= width: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def render(W, H, i, s, n, pin=False):
    tag, head, body, foot = s
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    pad = 90; tw = W - 2 * pad
    d.ellipse((W - 420, -260, W + 260, 420), fill=(24, 22, 64))
    if os.path.exists(AV):
        a = Image.open(AV).convert("RGBA").resize((72, 72)); im.paste(a, (pad, pad), a)
    d.text((pad + 90, pad + 14), "Flieva", font=ImageFont.truetype(B, 38), fill=WHITE)
    if not pin: d.text((W - pad, pad + 18), f"{i+1}/{n}", font=ImageFont.truetype(B, 32), fill=MUTED, anchor="ra")
    hs = 88 if i == 0 else 76
    bsz = 42
    hf = ImageFont.truetype(B, hs); bf = ImageFont.truetype(R, bsz); tf = ImageFont.truetype(B, 34)
    hl = wrap(d, head, hf, tw); bl = wrap(d, body, bf, tw)
    lh = int(bsz * 1.42)
    total = 60 + 40 + len(hl) * int(hs * 1.18) + 80 + len(bl) * lh
    y = max(pad + 160, (H - total) // 2)
    pw = d.textlength(tag, font=tf) + 48
    d.rounded_rectangle((pad, y, pad + pw, y + 60), 30, fill=VIOLET)
    d.text((pad + 24, y + 30), tag, font=tf, fill=WHITE, anchor="lm"); y += 100
    for l in hl:
        d.text((pad, y), l, font=hf, fill=WHITE); y += int(hs * 1.18)
    y += 30
    d.rectangle((pad, y, pad + 120, y + 8), fill=VIOLET); y += 50
    for l in bl:
        d.text((pad, y), l, font=bf, fill=MUTED if i else WHITE); y += lh
    last = (i == n - 1)
    if foot:
        ff = ImageFont.truetype(B if last else R, 40 if last else 30)
        d.text((pad, H - pad - 40), foot, font=ff, fill=VIOLET if last else MUTED)
    if i == 0 and not pin:
        d.text((W - pad, H - pad - 40), "Swipe  >>", font=ImageFont.truetype(B, 40), fill=VIOLET, anchor="ra")
    return im

n = len(SLIDES)
for i, s in enumerate(SLIDES):
    render(1080, 1350, i, s, n).save(f"{OUT}/ig_{i+1}.jpg", quality=92)
    render(1080, 1920, i, s, n).save(f"{OUT}/tt_{i+1}.jpg", quality=92)

pin = ("CANADA PR", "How much money do you need for Canada's Express Entry?", "Proof of funds (canada.ca): 1 person $15,263, 2 people $19,001, 4 people $28,362 (CAD). Borrowed money doesn't count. CEC and valid job offer + work authorisation: exempt.", "flieva.com")
render(1000, 1500, n - 1, pin, n, pin=True).save(f"{OUT}/pinterest_card.jpg", quality=92)
print("ok")
