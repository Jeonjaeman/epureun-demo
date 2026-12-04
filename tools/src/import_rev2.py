# -*- coding: utf-8 -*-
# 2026-12-04 고객 수정2차 사진을 assets/photos 로 옮긴다 (한 번만 실행)
import json, os, sys
from PIL import Image, ImageOps
sys.stdout.reconfigure(encoding='utf-8')
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(R, '..', '수정2차', '원본', '20261203_이푸른티에스 추가수정')
MAP = {
 '계단청소': 'r2-stairs', '고소유리청소': 'r2-highglass', '관공서정기청소': 'r2-govreg', '관공서청소': 'r2-gov',
 '낙엽망설치': 'r2-leafnet', '냄새제거': 'r2-odor', '냉매가스점검 및 충전': 'r2-gas', '디퓨저청소': 'r2-diffuser',
 '모기소독': 'r2-mosquito', '물품': 'r2-supplies', '바닥왁스코팅': 'r2-wax', '배수로청소': 'r2-drain',
 '분리수거': 'r2-recycle', '사무실정기청소': 'r2-office', '소독증발급': 'r2-cert', '시트지제거': 'r2-film',
 '실내소독': 'r2-indoor', '쓰레기집청소 고독사': 'r2-trash', '외벽청소': 'r2-exwall', '육교 인조나무청소': 'r2-bridge',
 '인력파견근무': 'r2-staff', '일반청소': 'r2-general', '준공청소': 'r2-completion', '체육관 기숙사청소': 'r2-gym',
 '카페트청소': 'r2-carpet', '필터청소': 'r2-filter', '학교 관공서 닥트청소': 'r2-duct',
 '학교 및 관공서 에어컨청소': 'r2-aircon-pub', '학교정기청소': 'r2-schoolreg', '학교청소': 'r2-school',
 '해충방제': 'r2-pest', '화장실정기청소': 'r2-toilet',
}
WM = {'시트지제거 (2)', '쓰레기집청소 고독사 (1)', '학교정기청소 (1)', '학교청소 (3)'}  # 휴대폰 워터마크
man_p = os.path.join(R, 'assets', 'photos', 'manifest.json')
man = json.load(open(man_p, encoding='utf-8'))
n = 0
for f in sorted(os.listdir(SRC)):
    if not f.lower().endswith('.jpg'):
        continue
    stem = f[:-4]
    base, num = (stem.rsplit(' (', 1) + [''])[:2] if ' (' in stem else (stem, '1)')
    key = MAP[base] + '-' + num.rstrip(')')
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, f))).convert('RGB')
    if stem in WM:
        w, h = im.size
        im = im.crop((0, 0, w, int(h * 0.92)))
    im.thumbnail((1400, 1400))
    im.save(os.path.join(R, 'assets', 'photos', key + '.webp'), quality=84, method=6)
    man[key] = {'src': f, 'w': im.size[0], 'h': im.size[1]}
    n += 1
json.dump(man, open(man_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(n, 'photos')
