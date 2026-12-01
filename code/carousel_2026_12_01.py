"""Flieva daily carousel 2026-12-01: Schengen short-stay visa, apply yourself (visit visas)."""
from PIL import Image, ImageDraw, ImageFont
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "d/2026-12-01"
os.makedirs(OUT, exist_ok=True)
NAVY = (11, 10, 30); VIOLET = (99, 102, 255); WHITE = (255, 255, 255); MUTED = (190, 192, 230)
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
AV = "d/flieva-avatar.png"
SRC = "Source: European Commission, Migration and Home Affairs"

SLIDES = [
    ("SCHENGEN VISA", "Paying an agent for your Schengen visa? Read this first", "You can apply yourself. Here's the official checklist from the European Commission's page.", None),
    ("WHERE TO APPLY", "The country you'll stay in longest", "Visiting several Schengen countries? Apply to the consulate of the country where you'll spend the most time. Equal time? The first country you enter.", SRC),
    ("WHEN TO APPLY", "Not earlier than 6 months, not later than 15 days", "Apply at least 15 days before your trip and no earlier than 6 months before it. You may need to book an appointment first.", SRC),
    ("THE FEE", "€90 for adults, €45 for children 6-12", "That's the official visa fee. Visa application centres can add their own service fee on top. Anyone charging you to \"guarantee\" a visa: walk away.", SRC),
    ("DOCUMENTS", "Your checklist", "1. Application form + photo\n2. Passport valid 3+ months after you leave\n3. Travel medical insurance\n4. Proof of trip purpose, money and accommodation\n5. Proof you'll return home", SRC),
    ("THE WAIT", "Usually 15 days", "A decision normally takes 15 days. It can take up to 45 days if more checks or documents are needed. Don't book non-refundable tickets too early.", SRC),
    ("THE STAY", "Up to 90 days in any 180", "A Schengen visa is for short stays: up to 90 days in any 180-day period. Longer stays need a national visa.", SRC),
    ("FLIEVA", "Build your visa checklist on Flieva", "Official document checklists, visa-interview practice and travel planning, in one app.", "App Store · Google Play · flieva.com"),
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

pin = ("SCHENGEN VISA", "Apply for a Schengen visa yourself: the official checklist", "Apply to the country where you'll stay longest, 15 days to 6 months before travel. Fee €90 (€45 for children 6-12). Decision usually in 15 days, up to 45. Stay up to 90 days in any 180.", "flieva.com")
render(1000, 1500, n - 1, pin, n, pin=True).save(f"{OUT}/pinterest_card.jpg", quality=92)
print("ok")
