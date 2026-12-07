"""Flieva daily carousel 2026-12-07: fellowships, Mandela Washington Fellowship 2027 interviews."""
from PIL import Image, ImageDraw, ImageFont
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "d/2026-12-07"
os.makedirs(OUT, exist_ok=True)
NAVY = (11, 10, 30); VIOLET = (99, 102, 255); WHITE = (255, 255, 255); MUTED = (190, 192, 230)
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
AV = "d/flieva-avatar.png"
S1 = "Source: mandelawashingtonfellowship.org/apply"
S2 = S1

SLIDES = [
    ("US FELLOWSHIP", "Applied for the Mandela Washington Fellowship?", "Semifinalist interviews run from November 2026 to January 2027. Here is what the official page says, so you are ready.", None),
    ("WHAT IT IS", "6 weeks at a US university", "An executive-style institute at a US college or university, with US experts in business and trade, emerging technologies, and governance and security.", S1),
    ("WHO CAN APPLY", "The official rules", "Citizens of 49 Sub-Saharan African countries, living there\nAge 25 to 35 (exceptional 21 to 24)\nProficient in English\nEligible for a US J-1 visa\nNo dependents can come", S1),
    ("2027 TIMELINE", "Where things stand now", "Nov 2026 to Jan 2027: interviews\nFeb/Mar 2027: applicants told their status\nMar to May 2027: visa processing and orientation\nJune 2027: fellowship starts in the US", S1),
    ("THE INTERVIEW", "In person, at a US embassy", "Semifinalists are interviewed at the US embassy or consulate in their home country. Bring your passport or another government photo ID.", S1),
    ("BE READY", "What they score", "Your English\nYour record of accomplishment\nInterest in US partnerships\nCommitment to return to Sub-Saharan Africa\n\nFalse information makes you ineligible.", S1),
    ("NO SHORTCUTS", "Nobody can sell you a place", "It is a merit-based open competition. Ignore anyone asking you to pay to be selected. Missed the 13 Oct 2026 deadline? Watch the official site for the next cycle.", S1),
    ("FLIEVA", "Practise your interview with Flieva", "Interview practice and official document checklists in one app. No agent needed.", "App Store \u00b7 Google Play \u00b7 flieva.com"),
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

pin = ("US FELLOWSHIP", "Mandela Washington Fellowship: interview season", "Six-week institute at a US university for young leaders from 49 Sub-Saharan African countries (age 25 to 35). Interviews at US embassies Nov 2026 to Jan 2027; fellowship starts June 2027.", "flieva.com")
render(1000, 1500, n - 1, pin, n, pin=True).save(f"{OUT}/pinterest_card.jpg", quality=92)
print("ok")
