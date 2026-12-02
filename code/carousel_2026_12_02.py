"""Flieva daily carousel 2026-12-02: UAE job offers, who pays (Gulf jobs / scams)."""
from PIL import Image, ImageDraw, ImageFont
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "d/2026-12-02"
os.makedirs(OUT, exist_ok=True)
NAVY = (11, 10, 30); VIOLET = (99, 102, 255); WHITE = (255, 255, 255); MUTED = (190, 192, 230)
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
AV = "d/flieva-avatar.png"
SRC = "Source: UAE Government portal u.ae (updated 15 Oct 2026)"

SLIDES = [
    ("UAE JOBS", "UAE job offer asking you to pay a \"visa fee\"? Read this first", "What the UAE Government's own website says about who pays to bring you to work.", None),
    ("RECRUITMENT FEES", "Charging you recruitment fees is illegal", "The UAE Government says: \"Charging recruitment fees to prospective employees is illegal in the UAE.\"", SRC),
    ("WHO PAYS", "The employer pays", "The costs of recruitment and travel, and the expenses for your UAE residency permit, are paid by the employer you agree to work for.", SRC),
    ("THE JOB OFFER", "Keep a copy of the job offer you sign", "You sign a job offer in your country. The contract you sign after arriving in the UAE must match it.", SRC),
    ("YOUR PASSPORT", "Nobody may keep your passport", "Confiscating workers' passports is prohibited in the UAE.", SRC),
    ("YOUR SALARY", "Paid in full and on time", "The UAE enforces a Wages Protection System so that employees are paid in full and on time.", SRC),
    ("GET HELP", "Something wrong? Call 80084", "MoHRE's Labour Claims and Advisory Call Centre is toll-free on 80084. You can also file salary and labour complaints online.", SRC),
    ("FLIEVA", "Find Gulf jobs that mention visa sponsorship", "Search jobs that mention visa sponsorship. Scam check is included in Flieva plans.", "App Store · Google Play · flieva.com"),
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

pin = ("UAE JOBS", "UAE job offer? Who pays, explained", "Charging recruitment fees to prospective employees is illegal in the UAE. The employer pays recruitment, travel and residency permit costs. Keep a copy of the job offer you sign. Help: MoHRE 80084.", "flieva.com")
render(1000, 1500, n - 1, pin, n, pin=True).save(f"{OUT}/pinterest_card.jpg", quality=92)
print("ok")
