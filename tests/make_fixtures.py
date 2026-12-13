#!/usr/bin/env python3
"""Draw two mock card photos used by the scanner tests (a Rawhide Whip gear card and a Clutch Fighter fighting art)."""
import glob, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
fonts = glob.glob('/usr/share/fonts/**/*.ttf', recursive=True) + glob.glob('/System/Library/Fonts/**/*.ttf', recursive=True)
reg = next((f for f in fonts if f.endswith('DejaVuSans.ttf')), None)
bold = next((f for f in fonts if f.endswith('DejaVuSans-Bold.ttf')), reg)
F = lambda f, s: ImageFont.truetype(f, s) if f else ImageFont.load_default()

def gear():
    W, H = 750, 1050
    im = Image.new('RGB', (W + 200, H + 200), (60, 55, 50)); d = ImageDraw.Draw(im); ox, oy = 100, 100
    d.rounded_rectangle([ox, oy, ox + W, oy + H], 30, fill=(238, 236, 230))
    d.text((ox + W / 2, oy + 70), 'Rawhide Whip', font=F(reg, 64), fill=(30, 30, 30), anchor='mm')
    d.text((ox + W / 2, oy + 140), 'weapon, melee, whip, rawhide', font=F(reg, 30), fill=(60, 60, 60), anchor='mm')
    for v, y in [('3', 330), ('7+', 430), ('1', 530)]:
        d.rounded_rectangle([ox + 40, oy + y - 40, ox + 140, oy + y + 40], 12, fill=(40, 40, 40))
        d.text((ox + 90, oy + y), v, font=F(bold, 48), fill=(240, 240, 240), anchor='mm')
    d.text((ox + W / 2, oy + 800), 'Provoke: When you wound with this', font=F(reg, 32), fill=(30, 30, 30), anchor='mm')
    d.text((ox + W / 2, oy + 845), 'weapon, gain the priority target token.', font=F(reg, 32), fill=(30, 30, 30), anchor='mm')
    im.rotate(4, expand=True, fillcolor=(60, 55, 50)).save(os.path.join(HERE, 'fixtures', 'card.jpg'), quality=85)

def fighting_art():
    im = Image.new('RGB', (900, 1200), (50, 50, 50)); d = ImageDraw.Draw(im); ox, oy, W, H = 80, 80, 740, 1040
    d.rounded_rectangle([ox, oy, ox + W, oy + H], 30, fill=(236, 234, 228))
    d.text((ox + W / 2, oy + 80), 'Fighting Art', font=F(reg, 28), fill=(90, 90, 90), anchor='mm')
    d.text((ox + W / 2, oy + 150), 'Clutch Fighter', font=F(reg, 60), fill=(25, 25, 25), anchor='mm')
    for k, l in enumerate(['While you have 3 or more bleeding', 'tokens, gain +1 strength and', '+1 accuracy.']):
        d.text((ox + W / 2, oy + 700 + k * 48), l, font=F(reg, 34), fill=(30, 30, 30), anchor='mm')
    im.rotate(-3, expand=True, fillcolor=(50, 50, 50)).save(os.path.join(HERE, 'fixtures', 'fa.jpg'), quality=85)

os.makedirs(os.path.join(HERE, 'fixtures'), exist_ok=True)
gear(); fighting_art(); print('fixtures written')
