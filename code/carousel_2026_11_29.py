"""Flieva daily carousel 2026-11-29: Canada LMIA, who pays (Canada route explainer (jobs that mention visa sponsorship)."""
from PIL import Image, ImageDraw, ImageFont
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "d/2026-11-29"
os.makedirs(OUT, exist_ok=True)
NAVY = (11, 10, 30); VIOLET = (99, 102, 255); WHITE = (255, 255, 255); MUTED = (190, 192, 230)
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
AV = "d/flieva-avatar.png"
SRC = "Source: canada.ca (Temporary Foreign Worker Program)"

SLIDES = [
    ("WORK IN CANADA", "Canadian job offer 'with LMIA'? Read this before you pay anyone", "What an LMIA is, who pays for it, and how to check the job. All from the official canada.ca pages.", None),
    ("WHAT IT IS", "The employer applies, not you", "A Labour Market Impact Assessment (LMIA) is applied for by the Canadian employer who wants to hire a temporary foreign worker.", SRC),
    ("THE FEE", "$1,000 per position, paid by the employer", "Canada.ca: the processing fee \"can't be paid by nor be recovered from the temporary foreign workers\".", SRC),
    ("RECRUITMENT FEES", "No one recruiting for the employer may charge you", "The employer must make sure nobody recruiting on its behalf charges or recovers recruitment fees from the worker.", SRC),
    ("CHECK THE AD", "Real LMIA jobs are advertised first", "Before applying, the employer must advertise, usually on Canada's Job Bank, for at least 4 weeks in a row. Look for the job there and on the company's own site.", SRC),
    ("RED FLAG", "'Pay us for your LMIA'?", "Stop. Nobody can sell you an LMIA or promise a visa. Your own work permit fee is paid only on the official IRCC site.", "Never send money to WhatsApp-only 'agents'"),
    ("REPORT IT", "Canada has an official way to report abuse", "Canada.ca has an online form and a tip line to report abuse of temporary foreign workers. Employers can face penalties of up to $100,000 per violation.", SRC),
    ("FLIEVA", "Find jobs in Canada that mention visa sponsorship", "Search jobs, get document checklists and practise your interview. Scam check included in Flieva plans.", "App Store · Google Play · flieva.com"),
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

pin = ("WORK IN CANADA", "Canadian job offer with LMIA? Who pays, explained", "The employer applies and pays the $1,000 LMIA fee per position. The fee cannot be recovered from the worker, and no recruiter may charge you recruitment fees. Never pay an agent.", "flieva.com")
render(1000, 1500, n - 1, pin, n, pin=True).save(f"{OUT}/pinterest_card.jpg", quality=92)
print("ok")
