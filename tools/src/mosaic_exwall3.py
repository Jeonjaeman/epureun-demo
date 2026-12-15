# -*- coding: utf-8 -*-
# 고객 원본(수정2차/외벽청소 (3).jpg)에서 차량·크레인의 전화번호 세 곳을 모자이크해 r2-exwall-3.webp 를 다시 만든다
import os
from PIL import Image, ImageDraw, ImageFilter, ImageOps
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
im = ImageOps.exif_transpose(Image.open(os.path.join(R, '..', '수정2차', '원본', '20261203_이푸른티에스 추가수정', '외벽청소 (3).jpg'))).convert('RGB')
assert im.size == (900, 506)
N = 11   # 모자이크 한 칸(px)
mos = im.filter(ImageFilter.GaussianBlur(5)).resize((900 // N, 506 // N), Image.BOX).resize(im.size, Image.NEAREST)
mask = Image.new('L', im.size, 0)
d = ImageDraw.Draw(mask)
for poly in [[(653, 393), (790, 377), (792, 401), (757, 411), (659, 425)],      # 옆면
             [(562, 388), (587, 390), (586, 418), (570, 418), (562, 411)],      # 뒷유리
             [(694, 225), (749, 255), (749, 275), (702, 251), (692, 238)]]:     # 크레인
    d.polygon(poly, fill=255)
im.paste(mos, (0, 0), mask)
im.save(os.path.join(R, 'assets', 'photos', 'r2-exwall-3.webp'), quality=86, method=6)
im.crop((540, 170, 900, 506)).resize((1080, 1008), Image.LANCZOS).save(os.path.join(R, '.scratch', 'qa', 'ph.jpg'))
