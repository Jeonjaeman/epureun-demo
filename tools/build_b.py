# -*- coding: utf-8 -*-
"""이푸른티에스 B안 전체 페이지 생성기.

실행: python tools/build_b.py   (demo 폴더에서)
- 공통 머리말/꼬리말/메뉴는 여기서 한 번만 정의한다.
- 메인, 회사소개, 사업장클리닝 본문은 tools/src/*.main.html 을 고친다.
- 나머지 페이지 내용은 아래 데이터에서 만든다.
b/*.html 은 결과물이므로 직접 고치지 않는다.
"""
import json, os, re, html
from faq import FAQ

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROD = os.environ.get('EP_PROD') == '1'   # 카페24 운영본(../build_site.py)이 부를 때
OUT = os.environ.get('EP_OUT') or os.path.join(ROOT, 'b')
SRC = os.path.join(ROOT, 'tools', 'src')
MAN = json.load(open(os.path.join(ROOT, 'assets', 'photos', 'manifest.json'), encoding='utf-8'))
V_CSS, V_JS, V_IMG = 9, 9, 4

TEL = '1522-8657'
HOURS = '평일 08:00~20:00, 주말 08:00~18:00'
INSTA = 'https://www.instagram.com/igyeongmi441/'
BLOG = 'https://blog.naver.com/jkloveok'
KAKAO = 'https://pf.kakao.com/_YxlfxmX'

PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
ARROW = '<svg class="arr-r" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
IC_KAKAO = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3.6c-5 0-9 3.1-9 7 0 2.5 1.7 4.700 4.200 5.900l-.9 3.300c-.1.300.3.600.6.400l3.900-2.600c.4 0 .8.100 1.200.100 5 0 9-3.100 9-7s-4-7.100-9-7.100z"/></svg>'
IC_INSTA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.500" y="3.500" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.300" cy="6.700" r=".6" fill="currentColor"/></svg>'
IC_FORM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 4h8a2 2 0 0 1 2 2v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V6a2 2 0 0 1 2-2z"/><path d="M9 9h6M9 13h6M9 17h3"/></svg>'

e = html.escape


def dyn(name, sample):
    """운영본에서는 page.php 가 채울 자리, 시안에서는 예시"""
    return '<!--DYN:%s--><!--/DYN-->' % name if PROD else sample


def demo(s):
    return '' if PROD else s

# ------------------------------------------------------------------ 메뉴
NAV = [
    ('about', '회사소개', 'about.html', [
        ('인사말', '#greeting'), ('회사 개요', '#overview'), ('관리 원칙', '#principles'),
        ('주요 서비스', '#services'), ('오시는 길', '#location')]),
    ('service', '사업장클리닝/정기청소', 'service.html', [
        ('카페트청소', '#carpet'), ('바닥왁스청소', '#wax'), ('골프장카트청소', '#cart'),
        ('사무실정기청소', '#office'), ('관공서정기청소', '#gov'), ('학교정기청소', '#school'),
        ('화장실정기청소', '#toilet'), ('인력파견근무', '#staff'), ('계단청소', '#stairs'), ('분리수거', '#recycle')]),
    ('general', '학교, 관공서 청소 및 일반청소', 'general.html', []),
    ('aircon', '에어컨클리닝', 'aircon.html', []),
    ('building', '건물관리/배수로관리', 'building.html', []),
    ('sanitize', '방역소독/외부환경관리', 'sanitize.html', []),
    ('supplies', '물품납품', 'supplies.html', [
        ('롤화장지', '#products'), ('핸드타올', '#products'), ('곽티슈', '#products'), ('물비누', '#products'),
        ('세수비누', '#products'), ('각종 비닐', '#products'), ('배수구 트랩', '#products'), ('소변기 탈취제', '#products')]),
    ('community', '커뮤니티', 'notice.html', [
        ('공지사항', 'notice.html'), ('갤러리', 'gallery.html'), ('협력업체', 'partners.html'),
        ('실시간 견적문의', 'quote.html'), ('청소창업', 'startup.html'), ('교육상담', 'education.html')]),
]

# ------------------------------------------------------------------ 서비스 페이지 데이터
# item: id, 이름, 설명, 작업 범위, 사진[(파일, alt, 캡션)], 사진 없을 때 안내
PAGES = {
 'general': dict(
  title='학교, 관공서 청소 및 일반청소',
  lead='학교와 관공서 청소, 일반청소부터 공장, 물류창고, 준공 현장, 육교와 조형물처럼 한 번에 크게 손을 대야 하는 청소까지 맡습니다.',
  desc='이푸른티에스 학교, 관공서 청소 및 일반청소. 학교청소, 관공서청소, 일반청소, 쓰레기집, 공장/물류창고, 체육관/기숙사, 학교/관공서 닥트, 준공, 육교 인조나무, 구조물/조형물 청소.',
  vis=['school-0', 'factory-1', 'sculpture-1', 'police', 'warehouse-2', 'completion'],
  items=[
   ('school', '학교청소', '교실과 복도, 특별실, 교무실, 화장실 등 학교 시설을 학사 일정과 방학 기간에 맞춰 청소합니다.',
    ['교실·복도 바닥 청소', '특별실·교무실 청소', '유리창 청소', '화장실 청소', '계단·현관 청소'],
    [('r2-school-1', '학교 급식실 청소', ''), ('r2-school-2', '청소를 마친 교실', ''), ('r2-school-3', '교실을 청소하는 모습', '')], ''),
   ('gov', '관공서청소', '민원 공간과 사무 공간, 회의실, 건물 외부까지 업무 일정에 맞춰 청소합니다. 업무에 방해가 되지 않는 시간을 먼저 협의합니다.',
    ['민원실·사무 공간 청소', '회의실·복도 청소', '바닥 세척 및 왁스', '유리창·외부 유리 청소', '화장실 청소'],
    [('r2-gov-2', '고소작업차로 관공서 외부를 청소하는 모습', ''), ('r2-gov-3', '고소작업차로 관공서 건물 외부를 청소하는 모습', ''), ('r2-gov-1', '관공서 사무 공간 청소', ''), ('r2-gov-4', '청소를 마친 관공서 사무실', '')], ''),
   ('general', '일반청소', '사무실, 상가, 전시장, 체육시설처럼 필요한 때에 한 번씩 크게 손을 대야 하는 공간을 청소합니다.',
    ['바닥 세척 및 광택', '유리·창틀 청소', '전시장·공용 공간 청소', '물품 세척'],
    [('r2-general-1', '바닥을 장비로 세척하는 모습', ''), ('r2-general-2', '실내체육관 출입문 유리 청소', ''), ('r2-general-3', '전시장 바닥 청소', ''), ('r2-general-4', '물품을 고압 세척하는 모습', '')], ''),
   ('trash', '쓰레기집청소', '오래 쌓인 생활 쓰레기와 물건을 분류해 반출하고, 비워진 공간을 바닥부터 다시 청소합니다. 고독사 현장 정리도 맡습니다. 상황이 집마다 달라 현장을 보고 견적을 드립니다.',
    ['대량 쓰레기 수거 및 처리', '폐기물 분류 및 반출', '고독사 현장 정리', '오염된 공간 청소 및 살균', '악취 제거 및 탈취'],
    [('r2-trash-1', '물건과 쓰레기가 쌓인 실내', ''), ('r2-trash-2', '쓰레기를 분류하는 모습', ''), ('r2-trash-3', '쌓인 물건을 정리하는 작업자들', ''), ('r2-trash-4', '쓰레기를 반출하는 모습', '')], ''),
   ('factory', '공장/물류창고청소', '넓은 공장과 물류창고의 바닥, 벽면, 설비 주변을 장비로 청소합니다. 생산과 출고 일정에 맞춰 작업 구역을 나눕니다.',
    ['공장 내부 전체 청소', '물류창고 바닥·선반 청소', '분진·먼지 제거', '설비 주변 오염 제거', '벽면·천장·창문 세척', '폐기물 수거 및 정리'],
    [('factory-1', '공장 바닥 물청소 현장', ''), ('factory-4', '공장 바닥 연마 작업', ''), ('warehouse-2', '청소를 마친 물류창고 바닥', '')], ''),
   ('gym', '체육관/기숙사청소', '체육관과 기숙사처럼 여러 사람이 함께 쓰는 공간을 동선에 맞춰 청소합니다.',
    ['체육관 바닥 청소', '관람석 청소', '기숙사 공용 공간 청소', '창문·유리 세척', '화장실·샤워실 청소 및 살균'],
    [('r2-gym-4', '체육관 바닥을 청소하는 모습', ''), ('r2-gym-2', '체육관 관람석 의자 청소', ''), ('r2-gym-1', '체육관 관람석 청소', ''), ('r2-gym-3', '청소를 마친 기숙사 복도', '')], ''),
   ('duct', '학교/관공서 닥트청소', '급식실과 주방의 후드, 닥트에 쌓인 기름때와 먼지를 걷어 냅니다. 학교 방학과 기관 일정에 맞춰 작업합니다.',
    ['급식실·주방 후드 청소', '닥트 내부 기름때 제거', '천장·벽면 오염 제거', '작업 구역 보양 및 정리'],
    [('r2-duct-1', '급식실 후드와 닥트를 청소하는 모습', ''), ('r2-duct-2', '급식실 닥트 세척 작업', ''), ('r2-duct-3', '급식실 천장 닥트 청소', '')], ''),
   ('completion', '준공청소', '신축, 증축, 리모델링 공사가 끝난 뒤 남은 분진과 시멘트 가루, 잔재물을 치워 바로 쓸 수 있는 공간으로 정리합니다.',
    ['바닥 분진 및 오염물 제거', '창문·유리 세척 및 얼룩 제거', '벽면·천장 먼지 제거', '화장실·위생시설 청소', '실내 시설물 세부 청소', '공사 잔재물 수거 및 정리'],
    [('r2-completion-1', '준공 현장 외부 청소', ''), ('r2-completion-2', '공장 설비 준공청소', ''), ('r2-completion-3', '준공 후 실내 바닥 청소', ''), ('r2-completion-4', '준공 현장 설비 주변 청소', '')], ''),
   ('bridge', '육교 인조나무청소', '육교와 실내 조경의 인조나무, 덮개, 난간에 쌓인 먼지를 장비를 써서 높은 곳까지 닦아 냅니다.',
    ['인조나무 잎·가지 먼지 제거', '육교 덮개 유리 청소', '난간·바닥 청소', '비계·사다리 고소 작업'],
    [('r2-bridge-1', '육교 덮개를 청소하는 작업자', ''), ('r2-bridge-3', '육교 위에서 청소하는 모습', ''), ('r2-bridge-4', '실내 인조나무를 청소하는 모습', ''), ('r2-bridge-2', '비계 위에서 인조나무를 청소하는 모습', '')], ''),
   ('sculpture', '구조물/조형물청소', '건물 외부 구조물과 대형 조형물의 묵은 때, 이끼, 먼지를 고소작업차와 세척 장비로 제거합니다.',
    ['건축물 외부 구조물 청소', '공공 조형물 세척 및 오염 제거', '타일·석재·금속 외장재 청소', '이끼·곰팡이 제거', '고압 세척'],
    [('sculpture-1', '고소작업차로 대형 조형물을 청소하는 모습', ''), ('sculpture-2', '조형물 상부를 세척하는 작업자', ''), ('sculpture-3', '조형물 표면 고압 세척', '')], ''),
  ],
  steps_lead='현장마다 규모와 상태가 달라, 먼저 보고 계획을 세운 뒤 작업합니다.',
  steps=[('현장 확인 및 상담', '공간의 규모와 오염 상태를 확인하고 필요한 작업을 정리합니다.'),
         ('청소 계획 수립', '작업 범위와 인력, 장비, 일정을 정합니다.'),
         ('청소 진행', '구역을 나눠 순서대로 청소합니다.'),
         ('점검 및 보완', '남은 오염이 없는지 확인하고 미흡한 부분을 다시 손봅니다.'),
         ('정리 및 인계', '폐기물을 반출하고 결과를 함께 확인합니다.')]),

 'aircon': dict(
  title='에어컨클리닝',
  lead='가정용부터 사무실과 학교, 관공서의 천장형 에어컨까지 분해해서 세척합니다. 필터와 디퓨저, 냉매가스도 함께 관리합니다.',
  desc='이푸른티에스 에어컨클리닝. 가정용, 기업용, 학교 및 관공서 에어컨청소, 필터청소, 디퓨저청소, 냉매가스 점검 및 충전.',
  vis=['aircon-6', 'aircon-4', 'aircon-5', 'aircon-3', 'aircon-2', 'fan'],
  items=[
   ('home', '가정용 에어컨청소', '벽걸이형과 스탠드형 에어컨을 분해해 필터와 커버, 팬, 열교환기를 세척합니다.',
    ['벽걸이형', '스탠드형', '필터·커버 세척', '팬·열교환기 세척'],
    [('aircon-1', '분해한 에어컨 내부', '')], ''),
   ('biz', '기업용 에어컨청소', '사무실과 상업시설, 공장의 천장형 시스템 에어컨을 분해 세척합니다. 대수가 많은 현장은 구역별로 나눠 진행합니다.',
    ['사무실', '상업시설', '공장', '천장형 시스템 에어컨'],
    [('aircon-6', '천장형 에어컨을 분해해 청소하는 모습', ''), ('aircon-5', '천장형 에어컨 작업', '')], ''),
   ('public', '학교 및 관공서 에어컨청소', '교실과 강당, 사무 공간에 설치된 여러 대의 에어컨을 방학이나 업무 일정에 맞춰 청소합니다.',
    ['학교', '관공서', '공공기관', '일정 협의 후 일괄 작업'],
    [('r2-aircon-pub-3', '강당 천장 에어컨을 청소하는 모습', ''), ('r2-aircon-pub-1', '에어컨을 분해해 옮기는 작업자', ''), ('r2-aircon-pub-2', '바닥을 보양하고 에어컨을 세척하는 모습', '')], ''),
   ('filter', '필터청소', '필터와 흡입구에 쌓인 먼지와 오염을 분해 세척으로 제거합니다.',
    ['먼지·오염 제거', '분해 세척', '건조 후 재조립'],
    [('r2-filter-1', '먼지가 쌓인 에어컨 필터', '작업 전'), ('r2-filter-2', '세척한 에어컨 필터', ''), ('r2-filter-3', '먼지가 낀 필터', '작업 전')], ''),
   ('diffuser', '디퓨저청소', '천장형 에어컨과 환기구의 디퓨저(바람 나오는 덮개)를 떼어 내 세척하고 말린 뒤 다시 답니다.',
    ['디퓨저 탈거', '세척 및 건조', '재설치'],
    [('r2-diffuser-3', '떼어 낸 디퓨저를 모아 둔 모습', ''), ('r2-diffuser-2', '세척을 마친 디퓨저', ''), ('r2-diffuser-1', '오염된 디퓨저', '작업 전')], ''),
   ('gas', '냉매가스 점검 및 충전', '압력계로 냉매량을 점검하고, 부족하면 충전합니다.',
    ['냉매량 점검', '부족 시 충전', '토출 온도 확인'],
    [('r2-gas-2', '압력계로 냉매를 점검하는 모습', ''), ('r2-gas-1', '실외기에 압력계를 연결한 모습', ''), ('r2-gas-3', '토출 온도를 재는 모습', '')], ''),
  ],
  steps_lead='에어컨 종류와 대수, 설치 환경을 먼저 확인합니다.',
  steps=[('현장 확인 및 상담', '에어컨 종류와 설치 환경, 사용 상태를 확인합니다.'),
         ('작업 계획 수립', '사용 일정에 맞춰 작업 범위와 순서를 정합니다.'),
         ('분해·세척 진행', '필터, 커버, 팬, 열교환기 등 주요 부품을 분해해 세척합니다.'),
         ('건조 및 점검', '세척 후 충분히 말리고 정상 작동을 확인합니다.'),
         ('완료 확인 및 안내', '작업 결과와 관리 방법을 안내해 드립니다.')]),

 'building': dict(
  title='건물관리/배수로관리',
  lead='외벽 방수와 고소 유리 청소, 실리콘과 시트지 제거처럼 건물 바깥을 돌보는 일과 배수로 관리를 맡습니다.',
  desc='이푸른티에스 건물관리/배수로관리. 외벽방수, 고소유리청소, 실리콘/시트지 제거, 배수로청소, 낙엽망 설치.',
  vis=['r2-highglass-1', 'glass-high', 'r2-leafnet-1', 'exglass-4', 'r2-highglass-3', 'exwall-5'],
  items=[
   ('waterproof', '외벽방수', '빗물이 스며드는 외벽을 확인하고 방수 작업을 합니다.',
    ['누수 부위 확인', '방수층 시공'],
    [('exwall-2', '고소작업차로 외벽을 작업하는 모습', '')], ''),
   ('highglass', '고소유리청소', '손이 닿지 않는 높은 곳의 유리를 고소작업차와 비계, 사다리를 써서 닦습니다.',
    ['건물 외부 유리', '로비·아트리움 유리', '고소작업차·비계 작업'],
    [('r2-highglass-1', '고소작업차로 원형 건물 유리를 닦는 모습', ''), ('r2-highglass-2', '사다리로 높은 창을 닦는 모습', ''), ('r2-highglass-3', '고소작업차로 곡면 유리를 닦는 모습', ''), ('r2-highglass-4', '고소작업차 외부 유리 작업', '')], ''),
   ('silicone', '실리콘/시트지 제거', '오래되어 변색된 실리콘과 유리, 외벽에 붙은 시트지를 제거하고 남은 접착제를 정리합니다.',
    ['실리콘 제거(창호, 외벽, 조인트)', '시트지 제거(유리, 외벽, 인테리어)', '접착제·이물질 잔여물 제거', '재시공 전 표면 정리'],
    [('r2-film-1', '유리창 시트지를 제거하는 모습', ''), ('r2-film-2', '시트지 제거 후 바닥을 정리하는 모습', ''), ('r2-film-3', '바닥 보양 후 시트지를 제거하는 모습', '')], ''),
   ('drain', '배수로청소', '건물 주변 배수로의 흙과 낙엽, 쓰레기를 걷어 내 물이 잘 빠지도록 합니다.',
    ['배수로 내부 이물질 제거', '막힘 해소', '고압 세척', '배수구 및 트렌치 청소'],
    [('r2-drain-1', '낙엽이 쌓인 지붕 배수로', '작업 전'), ('r2-drain-2', '배수로 낙엽을 걷어 내는 작업자', ''), ('r2-drain-3', '배수로 바닥 청소', ''), ('r2-drain-4', '청소를 마친 배수로', '작업 후')], ''),
   ('leafnet', '낙엽망 설치', '배수로와 홈통에 낙엽망을 설치해 낙엽과 이물질이 들어가 막히는 것을 줄입니다.',
    ['배수로 낙엽망', '홈통 낙엽망', '설치 후 상태 점검'],
    [('r2-leafnet-1', '지붕 배수로에 설치한 낙엽망', ''), ('r2-leafnet-2', '홈통에 설치한 낙엽망', ''), ('r2-leafnet-3', '지붕 끝 배수로 낙엽망', '')], ''),
  ],
  steps_lead='높은 곳에서 하는 작업이 많아 안전 계획을 먼저 세웁니다.',
  steps=[('현장 확인 및 상담', '외벽 상태와 누수 여부, 오염 정도를 확인합니다.'),
         ('작업 계획 수립', '작업 범위와 일정, 장비, 인력을 정합니다.'),
         ('작업 진행', '고소 장비를 써서 방수, 유리 청소, 배수로 작업을 진행합니다.'),
         ('점검 및 마무리', '작업 상태를 확인하고 보완이 필요한 부분을 손봅니다.'),
         ('결과 안내', '작업 결과와 이후 관리 방법을 안내해 드립니다.')]),

 'sanitize': dict(
  title='방역소독/외부환경관리',
  lead='학교, 사무실, 공장, 빌딩, 식당을 정기적으로 소독하고, 소독을 마친 뒤에는 소독필증을 발급해 드립니다. 해충방제와 냄새 제거도 맡습니다.',
  desc='이푸른티에스 방역소독/외부환경관리. 학교·사무실·공장·빌딩·식당 정기소독, 실내소독, 소독필증 발급, 해충방제, 모기퇴치, 냄새 제거.',
  vis=['sanitize', 'r2-pest-3', 'r2-indoor-2', 'r2-mosquito-1', 'r2-odor-2', 'r2-indoor-1'],
  video=True,
  items=[
   ('regular', '학교·사무실·공장·빌딩·식당 정기소독', '여러 사람이 함께 쓰는 시설을 정해진 주기로 소독합니다. 업무와 수업에 지장이 없는 시간을 협의해 진행합니다.',
    ['학교(교실, 급식실, 체육관)', '사무실(사무 공간, 회의실, 휴게실)', '공장(생산 라인, 작업장, 창고)', '빌딩(공용 공간, 엘리베이터, 로비)', '식당(주방, 홀, 창고, 화장실)'],
    [('sanitize', '보호복을 입고 소독약을 분무하는 모습', '')], ''),
   ('indoor', '실내소독', '실내 공간을 분무 방식으로 소독합니다.',
    ['분무 소독', '공용 공간', '접촉이 많은 부분'],
    [('r2-indoor-1', '보호복을 입고 실내소독을 준비하는 모습', ''), ('r2-indoor-2', '복도를 분무 소독하는 모습', '')], '필요한 때에 한 번만 신청하실 수도 있습니다.'),
   ('cert', '소독필증 발급', '소독을 마친 뒤 소독 사실을 확인하는 소독증명서를 발급해 드립니다.',
    ['학교, 학원 등 교육시설', '식당, 카페 등 식품접객업소', '공장, 물류창고 등 산업시설', '빌딩, 사무실 등 다중이용시설'],
    [('r2-cert-1', '이푸른티에스가 발급한 소독증명서 (고객 정보 가림)', '')], '점검이나 계약 때 소독 사실 증빙이 필요한 경우에 쓰실 수 있습니다.'),
   ('pest', '해충방제', '건물 안팎에 생기는 해충을 방제합니다. 발생 현황을 먼저 확인하고 방법을 정합니다.',
    ['바퀴벌레', '개미', '파리', '쥐', '발생 예방 관리'],
    [('r2-pest-3', '외부 수목에 방제약을 분무하는 모습', ''), ('r2-pest-1', '실내 방제 장비', ''), ('r2-pest-2', '해충 포획 트랩', '')], ''),
   ('mosquito', '모기퇴치', '건물 주변 화단과 배수구처럼 모기가 생기기 쉬운 곳을 중심으로 방제합니다.',
    ['건물 외부 방제', '화단·배수구 주변', '계절별 정기 관리'],
    [('r2-mosquito-1', '배수구 주변에 모기 방제를 하는 모습', ''), ('r2-mosquito-2', '화단 배수구 모기 방제', '')], ''),
   ('odor', '냄새 제거', '실내에 밴 냄새를 장비로 분무해 없앱니다. 쓰레기집, 오래 비운 공간, 공사 뒤 냄새가 남은 곳에 씁니다.',
    ['실내 냄새 제거', '분무 장비 작업', '쓰레기집·공실 탈취'],
    [('r2-odor-1', '냄새 제거 장비를 가동한 실내', ''), ('r2-odor-2', '분무로 냄새를 제거하는 모습', ''), ('r2-odor-3', '냄새 제거 장비', '')], ''),
  ],
  steps_lead='시설의 종류와 이용 형태에 맞춰 일정을 정합니다.',
  steps=[('현장 확인 및 상담', '시설 규모와 환경, 이용 형태를 확인합니다.'),
         ('소독 일정 협의', '업무와 운영에 지장이 없도록 일정을 조율합니다.'),
         ('방역소독 진행', '시설 전반을 순서대로 소독합니다.'),
         ('소독 결과 확인', '소독 범위와 결과를 안내해 드립니다.'),
         ('소독필증 발급', '소독을 마친 뒤 소독필증을 발급해 드립니다.')]),
}

SUPPLIES = [
    ('롤화장지', '화장실에 두는 대용량 롤화장지입니다.'),
    ('핸드타올', '세면대 옆에서 손을 닦는 데 쓰는 종이 타올입니다.'),
    ('곽티슈', '사무실, 휴게실, 접객 공간에 두는 티슈입니다.'),
    ('물비누', '세면대 디스펜서에 채워 쓰는 손 세정용 물비누입니다.'),
    ('세수비누', '기본 위생용 고형 비누입니다.'),
    ('각종 비닐', '쓰레기봉투, 분리수거 봉투 등 규격별 비닐입니다.'),
    ('배수구 트랩', '배수구의 악취와 벌레가 올라오는 것을 막는 트랩입니다.'),
    ('소변기 탈취제', '소변기에 놓아 냄새를 줄이는 탈취제입니다.'),
]

# 메인 서비스 카드: (page key, 대표사진 a, alt, 대표사진 b, alt)
SVC_CARDS = [
    ('service', 'wax-3', '광택이 살아난 복도', 'office-gov', '정기청소 중인 관공서 사무 공간'),
    ('general', 'factory-1', '공장 바닥 물청소 현장', 'sculpture-1', '고소작업차로 대형 조형물을 청소하는 모습'),
    ('aircon', 'aircon-6', '천장형 에어컨을 분해해 청소하는 모습', 'r2-diffuser-3', '떼어 낸 디퓨저'),
    ('building', 'r2-highglass-1', '고소작업차로 건물 유리를 닦는 모습', 'r2-leafnet-1', '배수로에 설치한 낙엽망'),
    ('sanitize', 'sanitize', '보호복을 입고 소독약을 분무하는 모습', 'r2-pest-3', '외부 수목 방제'),
    ('supplies', None, None, None, None),
]

QUOTE_ROWS = [
    ('2026-11-27', '김○○', '사업장클리닝/정기청소', '2026-12-07', 0),
    ('2026-11-26', '(주)○○물류', '공장/물류창고청소', '2026-12-12', 0),
    ('2026-11-24', '이○○', '에어컨클리닝', '2026-12-02', 1),
    ('2026-11-20', '○○초등학교', '학교청소', '2026-12-28', 1),
    ('2026-11-18', '박○○', '방역소독', '2026-11-25', 1),
    ('2026-11-13', '○○빌딩 관리실', '고소유리청소', '2026-11-21', 1),
    ('2026-11-10', '최○○', '준공청소', '2026-11-17', 1),
    ('2026-11-05', '○○골프클럽', '골프장카트청소', '2026-11-12', 1),
]

for key, _, _, subs in [(n[0], n[1], n[2], n[3]) for n in NAV]:
    if key in PAGES:
        subs.extend((it[1], '#' + it[0]) for it in PAGES[key]['items'])
NAVMAP = {n[0]: n for n in NAV}


# ------------------------------------------------------------------ 조각
def img(name, alt, lazy=True, cls=''):
    m = MAN[name]
    return '<img%s src="../assets/photos/%s.webp?v=%d" width="%d" height="%d" alt="%s"%s decoding="async">' % (
        ' class="%s"' % cls if cls else '', name, V_IMG, m['w'], m['h'], e(alt), ' loading="lazy"' if lazy else '')


def figure(name, alt, cap=''):
    m = MAN[name]
    ar = m['w'] / m['h']
    c = ' class="after"' if cap == '작업 후' else ''
    return '<figure%s style="--ar:%.4f">%s%s</figure>' % (c, ar, img(name, alt), '<figcaption>%s</figcaption>' % cap if cap else '')


def href(page_href, sub):
    return sub if sub.endswith('.html') else page_href + sub


def sns(cls):
    k = ('<a class="sns-b k" href="%s" target="_blank" rel="noopener" aria-label="카카오톡 상담">%s<span>카카오톡</span></a>' % (KAKAO, IC_KAKAO)) if KAKAO else \
        ('<span class="sns-b k" role="img" aria-label="카카오톡 상담 (채널 주소 준비 중)" title="카카오톡 채널 주소 준비 중">%s<span>카카오톡</span></span>' % IC_KAKAO)
    return ('<div class="%s">%s'
            '<a class="sns-b i" href="%s" target="_blank" rel="noopener" aria-label="인스타그램 새 창">%s<span>인스타그램</span></a>'
            '<a class="sns-b n" href="%s" target="_blank" rel="noopener" aria-label="네이버 블로그 새 창"><b aria-hidden="true">blog</b><span>블로그</span></a></div>') % (cls, k, INSTA, IC_INSTA, BLOG)


def header(cur):
    gnb = ''.join('<li><a class="gnb-l" href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if k == cur else '', e(t)) for k, t, h, _ in NAV)
    mega = ''.join('<div class="mega-col"><p class="mega-h"><a href="%s">%s</a></p><ul>%s</ul></div>' % (
        h, e(t), ''.join('<li><a href="%s" tabindex="-1">%s</a></li>' % (href(h, s), e(st)) for st, s in subs)) for k, t, h, subs in NAV)
    mnav = ''.join('<details%s><summary>%s</summary><ul><li class="go"><a href="%s">%s 바로가기</a></li>%s</ul></details>' % (
        ' open' if k == cur else '', e(t), h, e(t) if k != 'community' else '공지사항',
        ''.join('<li><a href="%s">%s</a></li>' % (href(h, s), e(st)) for st, s in subs)) for k, t, h, subs in NAV)
    return f'''<a class="skip" href="#main">본문 바로가기</a>
<div class="topbar"><div class="wrap"><p>2015년 창업 · 여성기업 · 건물위생관리업 · 소독업</p><div class="tb-r"><a href="tel:15228657">{PHONE}<span>상담전화</span> <strong>{TEL}</strong></a><span class="tb-hours">{HOURS}</span></div></div></div>
<header class="hd" id="hd">
  <div class="wrap hd-in">
    <a class="logo" href="index.html"><img src="../assets/brand/logo.png?v=2" width="1520" height="507" alt="이푸른티에스 홈"></a>
    <nav class="gnb" aria-label="주 메뉴"><ul>{gnb}</ul></nav>
    <button class="burger" type="button" aria-label="전체 메뉴 열기" aria-expanded="false" aria-controls="mnav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
  <div class="mega" aria-hidden="true"><div class="wrap mega-in">{mega}<div class="mega-foot"><span>현장 상황을 전화로 말씀해 주시면 방문 견적을 안내해 드립니다.</span><span class="mf-r"><a href="quote.html" tabindex="-1">실시간 견적문의</a><a href="tel:15228657" tabindex="-1">상담전화 {TEL}</a><em>{HOURS}</em></span></div></div></div>
</header>
<div class="mnav" id="mnav" aria-hidden="true" role="dialog" aria-label="전체 메뉴">
  <div class="mnav-hd"><a href="index.html"><img src="../assets/brand/logo.png?v=2" width="1520" height="507" alt="이푸른티에스 홈"></a><button class="mnav-close" type="button" aria-label="전체 메뉴 닫기"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
  <div class="mnav-body">{mnav}<a class="mnav-call" href="tel:15228657">{PHONE}전화 상담 {TEL}</a><p class="mnav-hours">{HOURS}</p>{sns('sns-row')}</div>
</div>'''


def footer():
    return f'''<footer class="ft">
  <div class="wrap">
    <div class="ft-in">
      <a class="ft-logo" href="index.html"><img src="../assets/brand/logo.png?v=2" width="1520" height="507" alt="이푸른티에스 홈" loading="lazy"></a>
      <div class="ft-info">
        <p><span>상호 이푸른티에스 (EPUREUN TS)</span><span>사업자등록번호 436-14-00623</span></p>
        <p><span>경기도 이천시 마장면 중부대로644번길 154</span><span>대표번호 {TEL}</span></p>
        <p><span>종합청소 · 건물위생관리업 · 소독업 · 여성기업 · 배상책임보험 가입</span></p>
        {sns('sns-row')}
      </div>
      <div class="ft-tel"><small>상담 전화</small><a href="tel:15228657">{TEL}</a><p class="ft-hours">평일 08:00~20:00<br>주말 08:00~18:00</p></div>
    </div>
    <div class="ft-bottom"><span>© 이푸른티에스. All rights reserved.</span><a class="ft-pv" href="privacy.html">개인정보처리방침</a><span>일부 이미지와 영상은 분위기 연출을 위해 제작되었습니다.</span></div>
  </div>
</footer>
<div class="fab">
  <button class="to-top" type="button" aria-label="맨 위로"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button>
  {sns('sns-fab')}
  <a class="fab-quote" href="quote.html">{IC_FORM}실시간 견적문의</a>
  <a class="fab-call" href="tel:15228657"><span class="ic">{PHONE}</span>전화 상담 {TEL}</a>
</div>
<div class="mbar"><a class="mbar-call" href="tel:15228657">{PHONE}전화 상담</a><a class="mbar-quote" href="quote.html">{IC_FORM}견적문의</a></div>
<script src="js/main.js?v={V_JS}"></script>
</body>
</html>
'''


def doc(slug, title, desc, cur, main):
    t = '이푸른티에스 | ' + title if title else '이푸른티에스 | 종합청소회사'
    s = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Asta+Sans:wght@300..800&family=Poppins:wght@500;600;700&display=swap">
<link rel="stylesheet" href="css/style.css?v={V_CSS}">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
{header(cur)}
<main id="main">
{main.strip()}
</main>
{footer()}'''
    assert '—' not in s and '–' not in s, slug
    assert '{{' not in s, (slug, re.findall(r'\{\{\w+\}\}', s))
    s = re.sub(r'<!--DEMO-->.*?<!--/DEMO-->', '', s, flags=re.S) if PROD else re.sub(r'<!--/?DEMO-->', '', s)
    open(os.path.join(OUT, slug + '.html'), 'w', encoding='utf-8', newline='\n').write(s)
    return s


EN = {'회사소개': 'About Us', '사업장클리닝/정기청소': 'Regular Cleaning', '학교, 관공서 청소 및 일반청소': 'General Cleaning', '에어컨클리닝': 'Air Conditioner', '건물관리/배수로관리': 'Building Care', '방역소독/외부환경관리': 'Sanitation', '물품납품': 'Supplies'}


def subvis(title, lead, photos, crumbs=()):
    ph = ''.join('<div>%s</div>' % img(p, '', lazy=False) for p in photos)
    cr = ''.join('%s<a href="%s">%s</a>' % (CHEV, h, e(t)) for t, h in crumbs)
    return f'''<section class="subvis" aria-labelledby="pg-h">
  <div class="subvis-photos" aria-hidden="true">{ph}</div>
  <div class="wrap">
    <nav class="crumb" aria-label="현재 위치"><a href="index.html">홈</a>{cr}{CHEV}<span aria-current="page">{e(title)}</span></nav>
    <span class="pg-en">{EN.get(title, 'Community').upper()}</span>
    <h1 id="pg-h">{e(title)}</h1>
    <p>{lead}</p>
  </div>
</section>'''


def subtabs(pairs, label='이 페이지의 항목'):
    return '<nav class="subtabs" aria-label="%s"><div class="wrap"><ul>%s</ul></div></nav>' % (
        label, ''.join('<li><a href="%s"%s>%s</a></li>' % (h, c, e(t)) for t, h, c in pairs))


def cta():
    return f'''<section class="sub-cta"><div class="wrap"><div class="call-box" data-reveal><div><h2>전화로 현장 상황을 말씀해 주시면<br>방문 견적을 안내해 드립니다.</h2><p class="cb-links"><a class="btn btn-line" href="quote.html">실시간 견적문의{ARROW}</a></p></div><div class="cb-tel"><a class="big-tel" href="tel:15228657">{PHONE}{TEL}</a><p class="tel-hours">{HOURS}</p></div></div></div></section>'''


def faq(key, off=False):
    li = ''.join('<div data-reveal><dt>%s</dt><dd>%s</dd></div>' % (e(q), e(a)) for q, a in FAQ[key])
    return f'''<section class="sub-sec{' sec-off' if off else ''}" id="faq"><div class="wrap sub-grid">
  <h2 class="sub-title" data-reveal><span class="cap">FAQ</span>자주 묻는 질문</h2>
  <dl class="faq">{li}</dl>
</div></section>'''


def process(steps, lead, off=True):
    li = ''.join('<li data-reveal><b>%02d</b><h3>%s</h3><p>%s</p></li>' % (i + 1, e(t), e(d)) for i, (t, d) in enumerate(steps))
    return f'''<section class="sub-sec{' sec-off' if off else ''}" id="process"><div class="wrap">
  <div class="sec-hd" data-reveal><div><span class="cap">Process</span><h2 class="sub-title">진행 절차</h2></div><p>{e(lead)}</p></div>
  <ol class="steps" data-stagger=".08">{li}</ol>
</div></section>'''


PR_ITEMS = [
    ('걸레 구분', '사무실용과 화장실용 <em>걸레를 구분</em>하여 위생적으로 사용합니다.'),
    ('주차별 관리', '월 4주를 기준으로 <em>주차별 청소 방식을 달리</em>하여 체계적으로 관리합니다.'),
    ('청소 매뉴얼', '<em>체계화된 청소 매뉴얼</em>을 바탕으로 일관되고 균일한 청소 품질을 제공합니다.'),
]


def pr_list():
    return '<ol class="pr-strong" data-stagger=".1">%s</ol>' % ''.join(
        '<li data-reveal><span class="pr-no" aria-hidden="true">%d</span><small>%s</small><p>%s</p></li>' % (i + 1, t, p) for i, (t, p) in enumerate(PR_ITEMS))


def principles_main():
    return f'''<section class="sec" id="principles" aria-labelledby="pr-h">
  <div class="wrap">
    <div class="pr-lead" data-reveal>
      <h2 id="pr-h"><em>정기청소</em>, 처음 선택이 중요합니다.</h2>
      <p class="pr-kicker">이푸른티에스는 이렇게 합니다</p>
    </div>
    <div class="pr-top">
      <div class="sec-hd" data-reveal><span class="cap">Principles</span><h3 class="pr-h3">현장마다 지키는<br>관리 원칙 3가지</h3><p>청소는 또 다른 인테리어입니다. 같은 공간도 꾸준히 관리하면 달라 보입니다. 그래서 정해 둔 원칙을 매번 같은 방식으로 지킵니다.</p></div>
      <div class="pr-img" data-reveal style="--d:.1s"><img src="../assets/gen/s-tools-960.webp" width="960" height="540" alt="색으로 구분한 걸레와 청소 도구 (분위기 연출 이미지)" loading="lazy" decoding="async"></div>
    </div>
    {pr_list()}
  </div>
</section>'''


def principles_sub():
    return f'''<section class="sub-sec" id="principles"><div class="wrap">
  <div class="pr-lead" data-reveal>
    <h2><em>정기청소</em>, 처음 선택이 중요합니다.</h2>
    <p class="pr-kicker">이푸른티에스는 이렇게 합니다</p>
  </div>
  <div class="pr-top">
    <h3 class="sub-title" data-reveal><span class="cap">Principles</span>현장마다 지키는<br>관리 원칙 3가지</h3>
    <div class="pr-img" data-reveal style="--d:.1s"><img src="../assets/gen/s-tools-960.webp" width="960" height="540" alt="색으로 구분한 걸레와 청소 도구 (분위기 연출 이미지)" loading="lazy" decoding="async"></div>
  </div>
  {pr_list()}
</div></section>'''


def svc_grid():
    out = []
    for key, a, aalt, b, balt in SVC_CARDS:
        _, title, h, subs = NAVMAP[key]
        names = [s[0] for s in subs]
        if key == 'supplies':
            media = img('r2-supplies-1', '납품하는 위생 비닐과 소모품', cls='a') + img('r2-supplies-2', '납품용 위생용품 상자', cls='b')
        else:
            media = img(a, aalt, cls='a') + (img(b, balt, cls='b') if b else '')
        lis = ''.join('<li%s>%s</li>' % (' class="x" style="--i:%d"' % (i - 4) if i >= 4 else '', e(n)) for i, n in enumerate(names))
        more = '<p class="svc-more">외 %d개 항목</p>' % (len(names) - 4) if len(names) > 4 else ''
        out.append(f'''<a class="svc" href="{h}" data-reveal>
      <div class="svc-media">{media}</div>
      <div class="svc-body"><h3><span>{e(title)}</span><span class="go">{CHEV}</span></h3><ul class="svc-list" aria-label="{e(title)} 세부 항목">{lis}</ul>{more}<span class="svc-link">자세히 보기</span></div>
    </a>''')
    return '<div class="svc-grid" data-stagger=".07">\n    ' + ''.join(out) + '\n    </div>'


def quote_board(heading_tag='h2', with_head=True):
    rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><span class="qt-st%s">%s</span></td></tr>' % (
        d, e(n), e(s), w, ' done' if st else '', '상담완료' if st else '접수') for d, n, s, w, st in QUOTE_ROWS)
    kakao = ('<a class="qt-btn k" href="%s" target="_blank" rel="noopener">%s<span><b>카카오톡 견적문의</b><small>카카오톡으로 편하게 문의하세요</small></span></a>' % (KAKAO, IC_KAKAO)) if KAKAO else \
            ('<span class="qt-btn k">%s<span><b>카카오톡 견적문의</b><small>카카오톡 채널 준비 중입니다</small></span></span>' % IC_KAKAO)
    head = f'''<div class="sec-hd" data-reveal>
      <div><span class="cap">Estimate</span><{heading_tag} id="qt-h">실시간 견적문의</{heading_tag}></div>
      <p>간단한 정보만 남겨 주시면 확인한 뒤 연락드립니다. 급하신 경우에는 전화가 가장 빠릅니다.</p>
    </div>''' if with_head else ''
    return f'''{head}
    <div class="qt" data-reveal>
      <div class="qt-side">
        <div class="qt-panel">
          <p class="qt-k">실시간 견적 현황</p>
          <p class="qt-n">{dyn('quote-count', '<b>%d</b>건' % len(QUOTE_ROWS))}</p>
          <dl>
            <div><dt>상담전화</dt><dd><a href="tel:15228657">{TEL}</a></dd></div>
            <div><dt>상담 시간</dt><dd>평일 08:00~20:00<br>주말 08:00~18:00</dd></div>
          </dl>
        </div>
        <div class="qt-btns">
          <a class="qt-btn f" href="quote.html#form">{IC_FORM}<span><b>온라인 견적문의</b><small>간단한 정보를 남겨 주세요</small></span></a>
          {kakao}
        </div>
      </div>
      <div class="qt-list">
        <div class="qt-scroll"><table>
          <thead><tr><th scope="col">작성일자</th><th scope="col">고객명</th><th scope="col">서비스 종류</th><th scope="col">희망 서비스일자</th><th scope="col">상태</th></tr></thead>
          <tbody>{dyn('quote-rows', rows)}</tbody>
        </table></div>
        <p class="qt-note">{'고객명은 첫 글자만 표시됩니다.' if PROD else '시안용 예시 목록입니다. 오픈 후에는 실제 접수 내역이 표시되며, 고객명은 일부만 보입니다.'}</p>
      </div>
    </div>'''


def quote_main():
    return f'''<section class="sec sec-off" id="quote" aria-labelledby="qt-h">
  <div class="wrap">
    {quote_board()}
  </div>
</section>'''


# ------------------------------------------------------------------ 페이지 만들기
def fill(s):
    rep = {'{{SVC_GRID}}': svc_grid, '{{PRINCIPLES}}': principles_main, '{{PRINCIPLES_SUB}}': principles_sub,
           '{{FAQ:service}}': lambda: faq('service', off=True), '{{QUOTE}}': quote_main, '{{CTA}}': cta, '{{HOURS}}': lambda: HOURS, '{{ARROW}}': lambda: ARROW,
           '{{PROCESS}}': lambda: process([('현장 확인 및 상담', '건물의 용도와 면적, 현재 상태를 확인합니다.'),
                                           ('관리 계획 수립', '청소 주기와 주차별 관리 항목, 투입 인원을 정합니다.'),
                                           ('정기청소 진행', '정해진 요일과 시간에 매뉴얼대로 청소합니다.'),
                                           ('점검', '청소 상태를 확인하고 미흡한 부분을 다시 손봅니다.'),
                                           ('의견 반영', '담당자 의견을 듣고 다음 관리에 반영합니다.')],
                                          '정기청소는 한 번으로 끝나지 않으므로, 처음에 기준을 함께 정해 둡니다.', off=False)}
    for k, f in rep.items():
        if k in s:
            s = s.replace(k, f())
    s = re.sub(r'\{\{PH:([^}]+)\}\}', lambda m: ''.join(figure(*x.split('|', 1)) for x in m.group(1).split(';')), s)
    s = re.sub(r'<h1 id="pg-h">([^<]+)</h1>', lambda m: '<span class="pg-en">%s</span>\n    <h1 id="pg-h">%s</h1>' % (EN.get(m.group(1), '').upper(), m.group(1)), s)
    s = re.sub(r'(assets/photos/[\w-]+\.webp)\?v=\d+', r'\1?v=%d' % V_IMG, s)
    return s


def read(name):
    return open(os.path.join(SRC, name), encoding='utf-8').read()


def build_static():
    doc('index', '', '2015년 창업 종합청소회사 이푸른티에스. 사무실·관공서·학교 정기청소, 공장 대청소, 유리·외벽, 에어컨, 방역소독. 상담전화 1522-8657.', '', fill(read('index.main.html')))
    doc('about', '회사소개', '이푸른티에스 회사소개. 2015년 창업, 여성기업, 건물위생관리업, 배상책임보험 가입. 관리 원칙과 주요 서비스.', 'about', fill(read('about.main.html')))
    doc('service', '사업장클리닝/정기청소', '이푸른티에스 사업장클리닝/정기청소. 카페트, 바닥왁스, 골프장카트, 사무실·관공서·학교·화장실 정기청소, 인력파견, 계단청소, 분리수거.', 'service', fill(read('service.main.html')))


def build_service_pages():
    for key, p in PAGES.items():
        arts = []
        for i, (iid, name, lead, chips, photos, note) in enumerate(p['items']):
            body = '<p>%s</p>' % e(lead)
            body += '<ul class="si-chips" aria-label="%s 작업 범위">%s</ul>' % (e(name), ''.join('<li>%s</li>' % e(c) for c in chips))
            if photos:
                body += '<div class="si-photos">%s</div>' % ''.join(figure(*ph) for ph in photos)
            if note:
                body += '<p class="si-text">%s</p>' % e(note)
            arts.append(f'''<article class="si" id="{iid}">
    <div data-reveal><span class="si-no">{i + 1:02d}</span><h3>{e(name)}</h3></div>
    <div data-reveal style="--d:.08s">{body}</div>
  </article>''')
        video = ''
        if p.get('video'):
            video = '''<section class="sub-sec"><div class="wrap">
  <div class="mist" data-reveal>
    <div class="mist-media"><video muted playsinline loop autoplay preload="metadata" poster="../assets/gen/v-mist.webp" aria-label="사무실에 소독 분무가 퍼지는 분위기 연출 영상"><source src="../assets/gen/v-mist.mp4" type="video/mp4"></video><span class="tag">분위기 연출 영상</span></div>
    <div class="mist-body"><span class="cap">Sanitation</span><h2>정기소독을 하고<br>소독필증을 발급해 드립니다.</h2><p>소독 일자와 대상, 방법이 적힌 소독필증으로 시설의 위생 관리 이력을 남기실 수 있습니다.</p><ul class="mist-points"><li>학교·사무실·공장·빌딩·식당 정기소독</li><li>실내소독, 해충방제, 모기퇴치</li><li>소독필증 발급</li></ul></div>
  </div>
</div></section>'''
        main = '\n'.join([
            subvis(p['title'], e(p['lead']), p['vis']),
            subtabs([(it[1], '#' + it[0], '') for it in p['items']]),
            video,
            '<section class="sub-sec"><div class="wrap">\n  ' + ''.join(arts) + '\n</div></section>',
            process(p['steps'], p['steps_lead']),
            faq(key),
            cta()])
        doc(key, p['title'], p['desc'], key, main)


def build_supplies():
    cards = ''.join('<li data-reveal><b>%02d</b><h3>%s</h3><p>%s</p></li>' % (i + 1, e(n), e(d)) for i, (n, d) in enumerate(SUPPLIES))
    main = '\n'.join([
        subvis('물품납품', '청소에 쓰는 위생용품과 소모품을 필요한 만큼 납품합니다. 정기청소와 함께 맡기시면 떨어지기 전에 채워 드립니다.',
               ['toilet', 'wax-2', 'office-gov', 'steam', 'indoor-1', 'school-2']),
        subtabs([('납품 품목', '#products', ''), ('주문 절차', '#process', '')]),
        f'''<section class="sub-sec" id="products"><div class="wrap">
  <div class="sp-top">
    <div data-reveal><h2 class="sub-title"><span class="cap">Supplies</span>납품 품목</h2><p class="sp-lead">사무실, 학교, 공장, 빌딩, 식당에서 매일 쓰는 위생용품 여덟 가지입니다. 사진은 실제로 납품하는 품목입니다. 목록에 없는 품목도 전화로 문의해 주세요.</p></div>
    <div class="sp-photos si-photos" data-reveal style="--d:.1s">{figure('r2-supplies-1', '실제로 납품하는 위생 비닐과 소모품')}{figure('r2-supplies-2', '납품용 위생용품 상자')}</div>
  </div>
  <ul class="sp-grid" data-stagger=".05">{cards}</ul>
  <p class="weeks-note" data-reveal>규격과 수량, 납품 주기는 상담으로 정합니다.</p>
</div></section>''',
        process([('상담 및 문의', '필요한 품목과 수량을 말씀해 주세요.'), ('견적 안내', '품목별 견적과 공급 조건을 안내해 드립니다.'),
                 ('주문 확정', '수량과 납품 일정을 확정합니다.'), ('납품 진행', '약속한 일정에 맞춰 납품합니다.'),
                 ('추가 주문', '떨어지기 전에 추가 주문을 받아 이어서 공급합니다.')], '전화 한 통으로 주문하실 수 있습니다.'),
        faq('supplies'),
        cta()])
    main = main.replace('<h2 class="sub-title">진행 절차</h2>', '<h2 class="sub-title">주문 절차</h2>')
    doc('supplies', '물품납품', '이푸른티에스 물품납품. 롤화장지, 핸드타올, 곽티슈, 물비누, 세수비누, 각종 비닐, 배수구 트랩, 소변기 탈취제.', 'supplies', main)


COMM = [('공지사항', 'notice.html'), ('갤러리', 'gallery.html'), ('협력업체', 'partners.html'),
        ('실시간 견적문의', 'quote.html'), ('청소창업', 'startup.html'), ('교육상담', 'education.html')]
COMM_VIS = ['glass-lobby-1', 'wax-3', 'school-1', 'factory-4', 'exglass-0', 'sculpture-4']


def comm_page(slug, title, lead, desc, body, vis=None):
    tabs = subtabs([(t, h, ' class="is-on" aria-current="page"' if h == slug + '.html' else '') for t, h in COMM], '커뮤니티 메뉴')
    tabs = tabs.replace('class="subtabs"', 'class="subtabs subtabs-page"')
    main = '\n'.join([subvis(title, lead, vis or COMM_VIS, crumbs=[('커뮤니티', 'notice.html')] if slug != 'notice' else ()), tabs, body, *([faq('quote')] if slug == 'quote' else []), cta()])
    if slug == 'notice':
        main = main.replace('<span aria-current="page">공지사항</span>', '<a href="notice.html">커뮤니티</a>' + CHEV + '<span aria-current="page">공지사항</span>', 1)
    doc(slug, title, desc, 'community', main)


EXTRA_GALLERY = [
    ('glass-lobby-2', 'glass', '로비 유리 청소'), ('glass-dome-1', 'glass', '천장 돔 유리 청소'), ('exglass-1', 'glass', '외부 유리 청소'),
    ('exglass-2', 'glass', '외부 유리 청소'), ('exglass-3', 'glass', '외부 유리 고소 청소'), ('exwall-2', 'glass', '외벽 고소 작업'),
    ('exwall-4', 'glass', '외벽 고소 작업'), ('exwall-5', 'glass', '외벽 고소 작업'), ('glass-1', 'glass', '건물 유리 청소'),
    ('glass-2', 'glass', '건물 유리 청소'), ('glass-5', 'glass', '로비 고소 유리 청소'), ('wall-repair', 'glass', '건물 외벽 보수'),
    ('factory-2', 'special', '공장 설비 주변 청소'), ('factory-3', 'special', '공장 설비 청소'), ('factory-5', 'special', '공장 바닥 보양 작업'),
    ('factory-6', 'special', '공장 고소 청소'), ('factory-7', 'special', '설비 바닥 세척'), ('storage', 'special', '창고 정리 청소'),
    ('sculpture-2', 'special', '조형물 상부 세척'), ('sculpture-3', 'special', '조형물 고압 세척'), ('sculpture-4', 'special', '대형 조형물 청소'),
    ('building-1', 'special', '공사 뒤 실내 정리'), ('trash-after', 'special', '쓰레기집 청소 후 주방'),
    ('wax-2', 'regular', '왁스 작업을 마친 강당'), ('school-0', 'regular', '학교 컴퓨터실 청소'), ('school-3', 'regular', '학교 복도 청소'),
    ('police', 'regular', '관공서 건물'), ('subway-2', 'regular', '계단 청소'), ('indoor-2', 'regular', '실내 바닥 청소'),
    ('interior-1', 'regular', '실내 유리와 창틀 청소'), ('interior-2', 'regular', '실내 청소'), ('building-2', 'regular', '건물 실내 청소'),
    ('building-3', 'regular', '건물 로비 청소'), ('regular', 'regular', '사무 공간 정기청소'), ('steam', 'regular', '세면대 스팀 청소'),
    ('cart-after-2', 'regular', '청소를 마친 골프장 카트'), ('cart-wash', 'regular', '골프장 카트 청소'),
    ('aircon-1', 'aircon', '에어컨 분해 청소'), ('aircon-3', 'aircon', '분해한 에어컨 부품'),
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
    ('r2-mosquito-1', 'sanitize', '배수구 모기 방제'), ('r2-odor-2', 'sanitize', '냄새 제거 분무'),
]]
CATN = {'glass': '유리·외벽', 'special': '일반·특수청소', 'regular': '정기청소', 'aircon': '에어컨', 'sanitize': '방역'}


def build_community():
    # 공지사항
    comm_page('notice', '공지사항', '이푸른티에스의 소식과 안내를 올립니다.', '이푸른티에스 공지사항.', f'''<section class="sub-sec"><div class="wrap">
  {dyn('notice', '')}<!--DEMO--><div class="bd-head" data-reveal><p class="bd-count">전체 <b>1</b>건</p><div class="bd-search" role="search"><input type="search" placeholder="검색어를 입력하세요" aria-label="공지사항 검색"><button type="button">검색</button></div></div>
  <div class="bd-scroll" data-reveal><table class="bd-table">
    <thead><tr><th scope="col" class="c-no">번호</th><th scope="col">제목</th><th scope="col" class="c-wr">작성자</th><th scope="col" class="c-dt">작성일</th></tr></thead>
    <tbody><tr><td class="c-no"><span class="bd-pin">공지</span></td><td class="c-tt"><a href="#post">홈페이지를 새로 단장했습니다</a></td><td class="c-wr">이푸른티에스</td><td class="c-dt">오픈일</td></tr></tbody>
  </table></div>
  <article class="bd-post" id="post" data-reveal>
    <h2>홈페이지를 새로 단장했습니다</h2>
    <p>이푸른티에스 홈페이지를 새로 단장했습니다. 하는 일과 실제 작업 사진을 한곳에서 보실 수 있도록 정리했습니다.</p>
    <p>견적은 실시간 견적문의나 상담전화 {TEL}로 문의해 주세요. 상담 시간은 {HOURS}입니다.</p>
  </article>
  <p class="bd-note" data-reveal>공지사항은 오픈 후 관리자 화면에서 직접 등록하고 고칠 수 있습니다.</p><!--/DEMO-->
</div></section>''')

    # 갤러리
    src = read('index.main.html')
    a = src.index('<div class="g-head"'); b = src.index('<p class="g-more"')
    grid = src[a:b].rstrip()
    assert grid.endswith('</div>')
    extra = ''.join('<figure class="g-item" data-cat="%s" data-caption="%s"><button class="g-btn" type="button" aria-label="%s 사진 크게 보기">%s<span class="g-cap">%s<small>%s</small></span></button></figure>' % (
        c, e(cap), e(cap), img(n, cap), e(cap), CATN[c]) for n, c, cap in EXTRA_GALLERY)
    grid = grid[:-6] + extra + '</div>'
    grid = grid.replace('<small>특수청소</small>', '<small>일반·특수청소</small>').replace('>특수청소</button>', '>일반·특수청소</button>')
    grid = re.sub(r'사진 \d+장', '사진 %d장' % grid.count('g-item"'), grid)
    a = src.index('<dialog class="lb"'); b = src.index('</dialog>', a) + 9
    comm_page('gallery', '갤러리', '꾸미지 않은 실제 작업 사진입니다. 분야를 고르면 해당 현장만 모아 볼 수 있고, 사진을 누르면 크게 보입니다.',
              '이푸른티에스 갤러리. 실제 작업 현장 사진.', fill(f'''<section class="sub-sec"><div class="wrap">
  {grid}
  <!--DEMO--><p class="bd-note" data-reveal>갤러리는 게시판으로 만들어, 오픈 후에도 관리자 화면에서 사진을 직접 올리고 분야를 지정할 수 있습니다.</p><!--/DEMO-->
</div></section>
{src[a:b]}'''))

    # 협력업체
    cards = ''.join('<li data-reveal><span class="pt-logo">로고</span><b>협력업체명</b><small>분야</small></li>' for _ in range(8))
    comm_page('partners', '협력업체', '이푸른티에스와 함께 일하는 협력업체를 소개합니다.', '이푸른티에스 협력업체.', f'''<section class="sub-sec"><div class="wrap">
  {dyn('partners', '')}<!--DEMO--><div class="bd-head" data-reveal><p class="bd-count">협력업체 목록</p></div>
  <ul class="pt-grid" data-stagger=".05">{cards}</ul>
  <p class="bd-note" data-reveal>협력업체 게시판 자리입니다. 업체명과 로고, 분야, 소개 글을 관리자 화면에서 등록하면 이 목록에 표시됩니다.</p><!--/DEMO-->
</div></section>''', vis=['exwall-5', 'factory-5', 'glass-5', 'warehouse-1', 'exwall-4', 'interior-1'])

    # 실시간 견적문의
    opts = ''.join('<option>%s</option>' % e(n[1]) for n in NAV[1:7])
    comm_page('quote', '실시간 견적문의', '간단한 정보만 남겨 주시면 확인한 뒤 연락드립니다.', '이푸른티에스 실시간 견적문의. 상담전화 1522-8657.', f'''<section class="sub-sec"><div class="wrap">
  {quote_board(with_head=False)}
</div></section>
<section class="sub-sec sec-off" id="form"><div class="wrap sub-grid">
  <div data-reveal><h2 class="sub-title"><span class="cap">Online Estimate</span>온라인 견적문의</h2><p class="qf-lead">표시(*)가 있는 항목은 꼭 적어 주세요. 확인한 뒤 남겨 주신 연락처로 연락드립니다.</p></div>
  <form class="qf" data-reveal style="--d:.08s" novalidate{' action="quote.php" method="post"' if PROD else ''}>
    <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
    <div class="qf-row">
      <label>이름 또는 업체명 *<input type="text" name="name" required autocomplete="name"></label>
      <label>연락처 *<input type="tel" name="tel" required inputmode="tel" placeholder="010-0000-0000" autocomplete="tel"></label>
    </div>
    <div class="qf-row">
      <label>서비스 종류 *<select name="svc" required><option value="">선택해 주세요</option>{opts}<option>기타</option></select></label>
      <label>희망 서비스일자<input type="date" name="date"></label>
    </div>
    <label>현장 주소(지역)<input type="text" name="addr" placeholder="예: 경기도 이천시" autocomplete="address-level2"></label>
    <label>문의 내용<textarea name="msg" rows="5" placeholder="건물 종류, 면적, 현재 상태 등을 적어 주시면 상담이 빨라집니다."></textarea></label>
    <div class="qf-privacy">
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
    </div>
    <div class="qf-foot"><button class="btn btn-call" type="submit">견적문의 보내기</button><p class="qf-msg" role="status" aria-live="polite"></p></div>
  </form>
</div></section>''', vis=['office-gov', 'glass-4', 'factory-1', 'aircon-6', 'school-1', 'exwall-1'])

    # 청소창업, 교육상담
    for slug, title, lead, h2, paras, points in [
        ('startup', '청소창업', '청소업 창업을 준비하시는 분께 현장에서 겪은 그대로 말씀드립니다.', '청소 창업 상담',
         ['이푸른티에스는 2015년부터 청소 현장에서 일해 왔습니다. 처음 시작할 때 무엇부터 준비해야 하는지, 현장에서는 어떤 일이 생기는지 겪은 그대로 말씀드립니다.',
          '과장해서 말씀드리지 않습니다. 상담은 전화로 먼저 받고, 필요하면 만나서 이야기합니다.'],
         ['창업 준비 상담', '분야별 현장 이야기', '장비와 도구 안내']),
        ('education', '교육상담', '청소 방법과 장비 사용, 현장 관리에 대한 교육을 상담해 드립니다.', '교육 상담',
         ['청소는 방법에 따라 결과가 달라집니다. 걸레를 구분해 쓰는 것처럼 기본이 되는 방법부터 바닥 왁스, 유리 청소처럼 손이 많이 가는 작업까지 교육 내용을 상담해 드립니다.',
          '교육 대상과 인원, 원하시는 내용을 말씀해 주시면 가능한 범위를 안내해 드립니다.'],
         ['기본 청소 방법', '바닥 왁스·유리 청소', '현장 관리와 매뉴얼'])]:
        comm_page(slug, title, lead, '이푸른티에스 ' + title + '.', f'''<section class="sub-sec"><div class="wrap sub-grid">
  <h2 class="sub-title" data-reveal><span class="cap">{'Start-up' if slug == 'startup' else 'Education'}</span>{h2}</h2>
  <div data-reveal style="--d:.08s">
    <div class="cs-body">{''.join('<p>%s</p>' % x for x in paras)}</div>
    <ul class="si-chips cs-chips">{''.join('<li>%s</li>' % x for x in points)}</ul>
    <div class="cs-how"><div><b>상담 방법</b><p>상담전화 <a href="tel:15228657">{TEL}</a> 또는 <a href="quote.html#form">온라인 문의</a></p></div><div><b>상담 시간</b><p>{HOURS}</p></div></div>
    <!--DEMO--><p class="bd-note">상담 내용과 진행 방식은 확인을 거쳐 보완할 예정입니다.</p><!--/DEMO-->
  </div>
</div></section>''', vis=['wax-1', 'indoor-1', 'glass-lobby-2', 'school-2', 'factory-4', 'office-gov'])


def build_privacy():
    secs = [
        ('수집하는 항목과 목적', '<p>이푸른티에스는 온라인 견적문의를 받을 때 아래 정보를 수집하며, 견적 안내, 문의 상담, 현장 확인, 상담 결과 회신에만 사용합니다.</p><ul><li>필수: 이름 또는 업체명, 연락처, 서비스 종류</li><li>선택: 현장 지역, 희망 서비스 일자, 문의 내용</li></ul>'),
        ('보유 및 이용 기간', '<p>문의 접수일로부터 1년간 보관한 뒤 파기합니다. 관계 법령에 따라 보관이 필요한 경우에는 해당 기간 동안 보관합니다.</p>'),
        ('견적 현황 표시', '<p>홈페이지의 실시간 견적 현황에는 작성일자, 첫 글자만 남긴 고객명, 서비스 종류, 희망 서비스일자, 처리 상태만 표시합니다. 연락처와 문의 내용은 공개하지 않습니다.</p>'),
        ('제3자 제공과 처리 위탁', '<p>수집한 개인정보를 제3자에게 제공하지 않습니다. 홈페이지 서버 운영은 호스팅 업체인 카페24(주)를 이용합니다.</p>'),
        ('파기 방법', '<p>보관 기간이 지난 전자 파일은 복구할 수 없는 방법으로 삭제합니다.</p>'),
        ('이용자의 권리', '<p>본인의 개인정보를 열람, 정정, 삭제하거나 처리를 멈추도록 언제든지 요청하실 수 있습니다. 상담전화로 요청하시면 본인 확인 뒤 바로 처리해 드립니다. 동의를 거부하실 수 있으나, 필수 항목에 동의하지 않으면 온라인 견적문의 접수가 어렵습니다.</p>'),
        ('안전 조치', '<p>접수 내용은 외부에서 열 수 없는 곳에 저장하고, 비밀번호로 보호된 관리자 화면에서만 확인합니다.</p>'),
        ('자동 수집 장치', '<p>방문자를 추적하는 쿠키를 사용하지 않습니다. 팝업의 "오늘 하루 열지 않기" 선택은 방문자의 브라우저에만 저장됩니다.</p>'),
        ('개인정보 보호 담당', f'<p>이푸른티에스 대표<br>상담전화 <a href="tel:15228657">{TEL}</a> ({HOURS})<br>경기도 이천시 마장면 중부대로644번길 154</p><p>개인정보 침해에 대한 상담은 개인정보침해신고센터(국번 없이 118)에서도 받으실 수 있습니다.</p>'),
    ]
    body = ''.join('<section><h2>%d. %s</h2>%s</section>' % (i + 1, t, b) for i, (t, b) in enumerate(secs))
    doc('privacy', '개인정보처리방침', '이푸른티에스 개인정보처리방침.', '', subvis('개인정보처리방침', '온라인 견적문의로 받은 개인정보를 어떻게 다루는지 안내합니다.', COMM_VIS)
        + '\n<section class="sub-sec"><div class="wrap"><div class="pv-doc">' + body + '<p class="pv-date">시행일: 2026년 12월 15일</p></div></div></section>')


if __name__ == '__main__':
    build_static()
    build_service_pages()
    build_supplies()
    build_community()
    build_privacy()
    print('built:', ', '.join(sorted(f for f in os.listdir(OUT) if f.endswith('.html'))))
