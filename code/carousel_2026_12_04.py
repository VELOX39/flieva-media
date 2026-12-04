"""Flieva daily carousel 2026-12-04: UK Skilled Worker visa, what GOV.UK requires (jobs that mention visa sponsorship)."""
from PIL import Image, ImageDraw, ImageFont
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "d/2026-12-04"
os.makedirs(OUT, exist_ok=True)
NAVY = (11, 10, 30); VIOLET = (99, 102, 255); WHITE = (255, 255, 255); MUTED = (190, 192, 230)
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
AV = "d/flieva-avatar.png"
SRC = "Source: GOV.UK Skilled Worker visa guidance"

SLIDES = [
    ("UK JOBS", "UK job \"with visa sponsorship\"? Check these 5 things first", "What GOV.UK says you need for a Skilled Worker visa, before you pay anyone anything.", None),
    ("1. THE EMPLOYER", "An employer approved by the Home Office", "You need a job offer from a UK employer approved by the Home Office, called a sponsor. Check the company on GOV.UK's register of licensed sponsors.", SRC),
    ("2. THE CERTIFICATE", "A certificate of sponsorship", "Your employer gives you a certificate of sponsorship with details of the role. It is an electronic record, not a paper document. Apply within 3 months of getting it.", SRC),
    ("3. THE JOB", "An eligible occupation", "Your job must match an eligible occupation code. Higher-skilled jobs qualify. Medium-skilled jobs only in limited cases, such as the immigration salary list.", SRC),
    ("4. THE SALARY", "Usually at least \u00a341,700 a year", "Or the 'going rate' for your job, whichever is higher. Some people can be paid less, for example if you're under 26. GOV.UK lists every case.", SRC),
    ("5. ENGLISH", "English at level B2", "Read, write, speak and understand English to at least B2. Ways to prove it include an approved English test (SELT) or a degree taught in English.", SRC),
    ("GOOD TO KNOW", "Apply up to 3 months before you start", "Decision usually in 3 weeks from outside the UK. The visa can last up to 5 years before you extend. Nobody can guarantee you a visa.", SRC),
    ("FLIEVA", "Find UK jobs that mention visa sponsorship", "Search jobs that mention visa sponsorship and practise for the English test. Scam check is included in Flieva plans.", "App Store \u00b7 Google Play \u00b7 flieva.com"),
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

pin = ("UK JOBS", "UK Skilled Worker visa: 5 things GOV.UK checks", "A Home Office-approved employer, a certificate of sponsorship, an eligible job, usually \u00a341,700+ a year (or the going rate), and English at B2.", "flieva.com")
render(1000, 1500, n - 1, pin, n, pin=True).save(f"{OUT}/pinterest_card.jpg", quality=92)
print("ok")
