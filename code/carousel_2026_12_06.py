"""Flieva daily carousel 2026-12-06: funded study, study in Germany (no tuition at most public universities) + student visa funds."""
from PIL import Image, ImageDraw, ImageFont
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "d/2026-12-06"
os.makedirs(OUT, exist_ok=True)
NAVY = (11, 10, 30); VIOLET = (99, 102, 255); WHITE = (255, 255, 255); MUTED = (190, 192, 230)
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
AV = "d/flieva-avatar.png"
S1 = "Source: DAAD, Costs of education and living"
S2 = "Source: German Embassy student visa sheet (1 Apr 2026)"

SLIDES = [
    ("STUDY ABROAD", "A degree in Germany with no tuition fees?", "At most public universities, yes. But you still need to show money for living costs. Here is what the official pages say.", None),
    ("TUITION", "Generally no fees at public universities", "DAAD: there are generally no fees for Bachelor's courses or most Master's courses at state higher education institutions.", S1),
    ("ONE EXCEPTION", "Baden-W\u00fcrttemberg charges", "Non-EU students there pay EUR 1,500 per semester. Some continuing-education Master's programmes elsewhere may also charge fees.", S1),
    ("NOT FREE", "The semester contribution", "Every student pays it, usually between EUR 70 and 430 per semester. It often includes a public transport ticket.", S1),
    ("STUDENT VISA", "Proof of money for living costs", "EUR 992 per month, EUR 11,904 for one year.\n\nShow it with a blocked account, a scholarship, or a formal letter of commitment from a sponsor.", S2),
    ("DOCUMENTS", "What the embassy asks for", "Unconditional admission letter\nProof of funds\nLanguage certificate\nHealth insurance\nCV, transcripts, passport, photos\nVisa fee: EUR 75", S2),
    ("TIMING", "Apply up to 6 months before", "Apply at the German embassy or consulate in your country, up to 6 months before you travel. Apply to the university yourself. Nobody can guarantee a visa.", S2),
    ("FLIEVA", "Plan your studies in Germany", "Document checklists, language-test practice and visa-interview practice in one app. No agent needed.", "App Store \u00b7 Google Play \u00b7 flieva.com"),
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

pin = ("STUDY IN GERMANY", "A degree in Germany with no tuition fees?", "Most public universities charge no tuition (Baden-W\u00fcrttemberg: EUR 1,500/semester for non-EU). Student visa: show EUR 992/month (EUR 11,904/year). Visa fee EUR 75.", "flieva.com")
render(1000, 1500, n - 1, pin, n, pin=True).save(f"{OUT}/pinterest_card.jpg", quality=92)
print("ok")
