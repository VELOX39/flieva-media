"""Flieva daily carousel 2026-11-30: UK English test (SELT) for visas (language tests)."""
from PIL import Image, ImageDraw, ImageFont
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "d/2026-11-30"
os.makedirs(OUT, exist_ok=True)
NAVY = (11, 10, 30); VIOLET = (99, 102, 255); WHITE = (255, 255, 255); MUTED = (190, 192, 230)
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
AV = "d/flieva-avatar.png"
SRC = "Source: GOV.UK (secure English language test, SELT)"

SLIDES = [
    ("UK VISA ENGLISH TEST", "Booked IELTS for your UK visa? Check it's the right one", "Only some English tests count for UK visa applications. Here's how to check, from the official GOV.UK page.", None),
    ("THE RULE", "It must be a SELT", "GOV.UK: \"If you intend to use an English language test in your immigration or nationality application, you must take one of the tests on the list.\"", SRC),
    ("APPROVED TESTS", "IELTS for UKVI, not just 'IELTS'", "IELTS options on the list: IELTS for UKVI or IELTS Life Skills. Others include PTE Academic UKVI, PTE Home, LanguageCert SELT, Trinity SELT and Skills for English UKVI.", SRC),
    ("3 CONDITIONS", "For your result to be accepted", "1. The test is on the approved list\n2. You sat it at an approved test location\n3. It was awarded in the 2 years before you apply", SRC),
    ("BOOKING", "Book on the test provider's own website", "GOV.UK warns that some third parties claim to be linked to official Home Office partners when they are not, and recommends official channels.", SRC),
    ("BEFORE TEST DAY", "Your booking must match your passport", "The details you book with must match your passport or ID document. GOV.UK says you should usually get a test within 28 days of booking.", SRC),
    ("PRACTISE FIRST", "Walk in ready, not nervous", "Do timed practice in reading, writing, listening and speaking before you pay for the real test.", None),
    ("FLIEVA", "Practise for your English test on Flieva", "Language-test practice with a numbered practice certificate, plus document checklists and visa-interview practice.", "App Store · Google Play · flieva.com"),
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

pin = ("UK VISA ENGLISH TEST", "Which English test counts for a UK visa?", "It must be a secure English language test (SELT) on the GOV.UK list, like IELTS for UKVI or PTE Academic UKVI, taken at an approved test location and awarded in the 2 years before you apply. Book on the provider's own website.", "flieva.com")
render(1000, 1500, n - 1, pin, n, pin=True).save(f"{OUT}/pinterest_card.jpg", quality=92)
print("ok")
