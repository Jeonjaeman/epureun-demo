# -*- coding: utf-8 -*-
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(R, 'tools', 'build_b.py'); s = open(p, encoding='utf-8').read()
def sub(a, b):
    global s
    assert a in s, a[:80]; s = s.replace(a, b, 1)
sub("""            media = '<span class="tag">연출 이미지</span><img class="a" src="../assets/gen/s-supplies-960.webp" width="960" height="640" alt="위생 소모품 정물 (분위기 연출 이미지)" loading="lazy" decoding="async">'""",
    """            media = img('r2-supplies-1', '납품하는 위생 비닐과 소모품', cls='a') + img('r2-supplies-2', '납품용 위생용품 상자', cls='b')""")
sub("""    <figure class="sp-img" data-reveal style="--d:.1s"><img src="../assets/gen/s-supplies-960.webp" width="960" height="640" alt="위생 소모품 정물 (분위기 연출 이미지)" loading="lazy" decoding="async"><figcaption class="tag">연출 이미지</figcaption></figure>""",
    """    <div class="sp-photos si-photos" data-reveal style="--d:.1s">{figure('r2-supplies-1', '실제로 납품하는 위생 비닐과 소모품')}{figure('r2-supplies-2', '납품용 위생용품 상자')}</div>""")
sub("사무실, 학교, 공장, 빌딩, 식당에서 매일 쓰는 위생용품 여덟 가지입니다. 목록에 없는 품목도 전화로 문의해 주세요.",
    "사무실, 학교, 공장, 빌딩, 식당에서 매일 쓰는 위생용품 여덟 가지입니다. 사진은 실제로 납품하는 품목입니다. 목록에 없는 품목도 전화로 문의해 주세요.")
sub("""    <label class="qf-agree"><input type="checkbox" name="agree" required><span>견적 상담을 위한 개인정보(이름, 연락처) 수집과 이용에 동의합니다. *</span></label>""",
    """    <div class="qf-privacy">
      <label class="qf-agree"><input type="checkbox" name="agree" required><span>개인정보 수집·이용에 동의합니다. *</span></label>
      <details class="qf-pv">
        <summary>개인정보 수집·이용 내용 보기</summary>
        <div class="qf-pv-body">
          <h3>개인정보 수집·이용 동의</h3>
          <p>이푸른티에스는 온라인 견적 문의에 대한 상담 및 회신을 위해 아래와 같이 개인정보를 수집·이용합니다.</p>
          <ul>
            <li><b>수집·이용 목적:</b> 견적 안내, 문의 상담, 현장 확인 및 상담 결과 회신</li>
            <li><b>수집 항목:</b> 이름 또는 업체명, 연락처, 서비스 종류<br>현장 지역, 희망 서비스 일자, 문의 내용은 선택 입력 항목입니다.</li>
            <li><b>보유·이용 기간:</b> 문의 접수일로부터 1년간 보관 후 파기합니다. 다만, 관계 법령에 따라 보관이 필요한 경우에는 해당 기간 동안 보관합니다.</li>
            <li><b>동의 거부 권리 및 불이익:</b> 개인정보 수집·이용 동의를 거부할 수 있습니다. 다만, 필수 항목에 동의하지 않으면 온라인 견적 문의 접수와 상담이 어렵습니다.</li>
          </ul>
        </div>
      </details>
    </div>""")
# 갤러리에 수정2차 사진 추가
sub("    ('aircon-1', 'aircon', '에어컨 분해 청소'), ('aircon-3', 'aircon', '분해한 에어컨 부품'),",
    """    ('aircon-1', 'aircon', '에어컨 분해 청소'), ('aircon-3', 'aircon', '분해한 에어컨 부품'),
] + [(k, c, cap) for k, c, cap in [
    ('r2-gov-2', 'special', '관공서 외부 고소 청소'), ('r2-gov-3', 'special', '관공서 건물 외부 청소'), ('r2-bridge-1', 'special', '육교 덮개 청소'),
    ('r2-bridge-4', 'special', '실내 인조나무 청소'), ('r2-bridge-3', 'special', '육교 청소'), ('r2-duct-1', 'special', '급식실 닥트 청소'),
    ('r2-duct-3', 'special', '급식실 천장 닥트 청소'), ('r2-gym-4', 'special', '체육관 바닥 청소'), ('r2-gym-2', 'special', '체육관 관람석 청소'),
    ('r2-general-2', 'special', '실내체육관 출입문 유리 청소'), ('r2-general-3', 'special', '전시장 바닥 청소'), ('r2-general-1', 'special', '바닥 장비 세척'),
    ('r2-completion-2', 'special', '공장 설비 준공청소'), ('r2-completion-3', 'special', '준공 후 실내 바닥 청소'), ('r2-trash-3', 'special', '쓰레기집 정리'),
    ('r2-highglass-1', 'glass', '원형 건물 고소 유리 청소'), ('r2-highglass-2', 'glass', '높은 창 유리 청소'), ('r2-highglass-3', 'glass', '곡면 유리 고소 청소'),
    ('r2-exwall-1', 'glass', '건물 외벽 고소 작업'), ('r2-exwall-2', 'glass', '관공서 외벽 고소 청소'), ('r2-exwall-3', 'glass', '건물 외부 고압 세척'),
    ('r2-film-1', 'glass', '유리창 시트지 제거'), ('r2-leafnet-1', 'glass', '배수로 낙엽망 설치'), ('r2-drain-2', 'glass', '배수로 낙엽 제거'),
    ('r2-carpet-1', 'regular', '강당 카페트 세척'), ('r2-wax-3', 'regular', '로비 바닥 왁스 코팅'), ('r2-wax-2', 'regular', '복도 왁스 코팅'),
    ('r2-office-1', 'regular', '사무실 정기청소'), ('r2-govreg-1', 'regular', '관공서 민원실 청소'), ('r2-schoolreg-3', 'regular', '학교 복도 정기청소'),
    ('r2-school-2', 'regular', '교실 청소'), ('r2-school-1', 'regular', '급식실 청소'), ('r2-stairs-1', 'regular', '계단 청소'),
    ('r2-toilet-2', 'regular', '화장실 정기청소'), ('r2-recycle-1', 'regular', '낙엽과 쓰레기 수거'),
    ('r2-aircon-pub-3', 'aircon', '강당 천장 에어컨 청소'), ('r2-diffuser-3', 'aircon', '디퓨저 세척'), ('r2-filter-1', 'aircon', '오염된 에어컨 필터'),
    ('r2-gas-2', 'aircon', '냉매가스 점검'),
    ('r2-pest-3', 'sanitize', '외부 수목 방제'), ('r2-indoor-2', 'sanitize', '복도 분무 소독'), ('r2-indoor-1', 'sanitize', '실내소독 준비'),
    ('r2-mosquito-1', 'sanitize', '배수구 모기 방제'), ('r2-odor-2', 'sanitize', '냄새 제거 분무'),""")
open(p, 'w', encoding='utf-8', newline='\n').write(s)
# fill(): {{PH:...}} 토큰 처리
s = open(p, encoding='utf-8').read()
a = "    s = re.sub(r'<h1 id=\"pg-h\">([^<]+)</h1>'"
assert a in s
s = s.replace(a, "    s = re.sub(r'\\{\\{PH:([^}]+)\\}\\}', lambda m: ''.join(figure(*x.split('|', 1)) for x in m.group(1).split(';')), s)\n" + a, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
