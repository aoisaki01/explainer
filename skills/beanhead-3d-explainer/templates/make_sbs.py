from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(r"out\test_5s_story")
pairs = [
    ("ref_02.jpg", "f_0006.jpg", "t=0.2s"),
    ("ref_10.jpg", "f_0030.jpg", "t=1.0s"),
    ("ref_20.jpg", "f_0060.jpg", "t=2.0s"),
    ("ref_35.jpg", "f_0105.jpg", "t=3.5s"),
    ("ref_45.jpg", "f_0135.jpg", "t=4.5s"),
]

W, H = 270, 480
sheet = Image.new("RGB", (W * len(pairs), H * 2 + 48), (18, 18, 22))
draw = ImageDraw.Draw(sheet)

for idx, (rname, oname, label) in enumerate(pairs):
    r_im = Image.open(OUT / "ref_frames" / rname).resize((W, H), Image.LANCZOS)
    o_im = Image.open(OUT / "frames" / oname).resize((W, H), Image.LANCZOS)
    sheet.paste(r_im, (idx * W, 24))
    sheet.paste(o_im, (idx * W, H + 48))
    draw.text((idx * W + 10, 5), f"REF {label}", fill=(255, 220, 120))
    draw.text((idx * W + 10, H + 29), f"OURS {label}", fill=(120, 240, 200))

sheet.save(OUT / "sbs_ref_vs_ours.jpg", quality=93)
print("Saved", OUT / "sbs_ref_vs_ours.jpg")
