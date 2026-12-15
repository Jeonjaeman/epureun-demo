# -*- coding: utf-8 -*-
# 2026-12-15 한 번만 실행: build_b.py 에 운영 빌드(EP_PROD=1) 갈래를 넣고 카카오 채널을 바꾼다
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def patch(rel, pairs):
    p = os.path.join(R, rel)
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (rel, s.count(a), a[:70])
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)


patch('tools/build_b.py', [
    ("OUT = os.path.join(ROOT, 'b')\n",
     "PROD = os.environ.get('EP_PROD') == '1'   # 카페24 운영본(../build_site.py)이 부를 때\n"
     "OUT = os.environ.get('EP_OUT') or os.path.join(ROOT, 'b')\n"),
    ("KAKAO = 'http://qr.kakao.com/talk/cnPtIiSP0mDSqBSz9BQc8KJGFng-'", "KAKAO = 'https://pf.kakao.com/_YxlfxmX'"),
    ("V_CSS, V_JS, V_IMG = 7, 7, 3", "V_CSS, V_JS, V_IMG = 8, 8, 3"),
    ("e = html.escape\n",
     "e = html.escape\n\n\ndef dyn(name, sample):\n"
     "    \"\"\"운영본에서는 page.php 가 채울 자리, 시안에서는 예시\"\"\"\n"
     "    return '<!--DYN:%s--><!--/DYN-->' % name if PROD else sample\n\n\n"
     "def demo(s):\n    return '' if PROD else s\n"),
    ('<p class="qt-n"><b>{len(QUOTE_ROWS)}</b>건</p>', '<p class="qt-n">{dyn(\'quote-count\', \'<b>%d</b>건\' % len(QUOTE_ROWS))}</p>'),
    ("<tbody>{rows}</tbody>\n        </table></div>\n        <p class=\"qt-note\">시안용 예시 목록입니다. 오픈 후에는 실제 접수 내역이 표시되며, 고객명은 일부만 보입니다.</p>",
     "<tbody>{dyn('quote-rows', rows)}</tbody>\n        </table></div>\n        <p class=\"qt-note\">{'고객명은 첫 글자만 표시됩니다.' if PROD else '시안용 예시 목록입니다. 오픈 후에는 실제 접수 내역이 표시되며, 고객명은 일부만 보입니다.'}</p>"),
    # 공지사항
    ("""<section class="sub-sec"><div class="wrap">
  <div class="bd-head" data-reveal><p class="bd-count">전체 <b>1</b>건</p>""",
     """<section class="sub-sec"><div class="wrap">
  {dyn('notice', '')}<!--DEMO--><div class="bd-head" data-reveal><p class="bd-count">전체 <b>1</b>건</p>"""),
    ("""  <p class="bd-note" data-reveal>공지사항은 오픈 후 관리자 화면에서 직접 등록하고 고칠 수 있습니다.</p>
</div></section>''')""",
     """  <p class="bd-note" data-reveal>공지사항은 오픈 후 관리자 화면에서 직접 등록하고 고칠 수 있습니다.</p><!--/DEMO-->
</div></section>''')"""),
    ("""  <p class="bd-note" data-reveal>갤러리는 게시판으로 만들어, 오픈 후에도 관리자 화면에서 사진을 직접 올리고 분야를 지정할 수 있습니다.</p>""",
     """  <!--DEMO--><p class="bd-note" data-reveal>갤러리는 게시판으로 만들어, 오픈 후에도 관리자 화면에서 사진을 직접 올리고 분야를 지정할 수 있습니다.</p><!--/DEMO-->"""),
    ("""  <div class="bd-head" data-reveal><p class="bd-count">협력업체 목록</p></div>""",
     """  {dyn('partners', '')}<!--DEMO--><div class="bd-head" data-reveal><p class="bd-count">협력업체 목록</p></div>"""),
    ("""  <p class="bd-note" data-reveal>협력업체 게시판 자리입니다. 업체명과 로고, 분야, 소개 글을 관리자 화면에서 등록하면 이 목록에 표시됩니다.</p>""",
     """  <p class="bd-note" data-reveal>협력업체 게시판 자리입니다. 업체명과 로고, 분야, 소개 글을 관리자 화면에서 등록하면 이 목록에 표시됩니다.</p><!--/DEMO-->"""),
    ("""    <p class="bd-note">상담 내용과 진행 방식은 확인을 거쳐 보완할 예정입니다.</p>""",
     """    <!--DEMO--><p class="bd-note">상담 내용과 진행 방식은 확인을 거쳐 보완할 예정입니다.</p><!--/DEMO-->"""),
    # 폼
    ('<form class="qf" data-reveal style="--d:.08s" novalidate>',
     '<form class="qf" data-reveal style="--d:.08s" novalidate{\' action="quote.php" method="post"\' if PROD else \'\'}>\n    <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">'),
    # 꼬리말 개인정보처리방침
    ('<div class="ft-bottom"><span>© 이푸른티에스. All rights reserved.</span>',
     '<div class="ft-bottom"><span>© 이푸른티에스. All rights reserved.</span><a class="ft-pv" href="privacy.html">개인정보처리방침</a>'),
    # 저장 직전 처리
    ("    assert '{{' not in s, (slug, re.findall(r'\\{\\{\\w+\\}\\}', s))\n",
     "    assert '{{' not in s, (slug, re.findall(r'\\{\\{\\w+\\}\\}', s))\n"
     "    s = re.sub(r'<!--DEMO-->.*?<!--/DEMO-->', '', s, flags=re.S) if PROD else re.sub(r'<!--/?DEMO-->', '', s)\n"),
    ("if __name__ == '__main__':\n", '''def build_privacy():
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
        + '\\n<section class="sub-sec"><div class="wrap"><div class="pv-doc">' + body + '<p class="pv-date">시행일: 2026년 12월 15일</p></div></div></section>')


if __name__ == '__main__':
'''),
    ("    build_community()\n    print(", "    build_community()\n    build_privacy()\n    print("),
])

patch('b/js/main.js', [
    ("lbImg.src = im.getAttribute('src');", "lbImg.src = im.getAttribute('data-full') || im.getAttribute('src');"),
    ("      msg.classList.remove('is-err');\n      msg.textContent = '시안 단계라 실제 접수는 되지 않습니다. 오픈 때 접수 기능이 연결됩니다.';\n",
     """      msg.classList.remove('is-err');
      var url = qf.getAttribute('action');
      if (!url) { msg.textContent = '시안 단계라 실제 접수는 되지 않습니다. 오픈 때 접수 기능이 연결됩니다.'; return; }
      var btn = $('button[type="submit"]', qf);
      btn.disabled = true;
      msg.textContent = '보내는 중입니다.';
      fetch(url, { method: 'POST', body: new FormData(qf) })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          if (j.ok) qf.reset();
          msg.classList.toggle('is-err', !j.ok);
          msg.textContent = j.message;
        })
        .catch(function () { msg.classList.add('is-err'); msg.textContent = '접수하지 못했습니다. 1522-8657로 전화해 주세요.'; })
        .then(function () { btn.disabled = false; });
"""),
])
css = os.path.join(R, 'tools', 'src', 'ref.css')
s = open(css, encoding='utf-8').read()
if '2026-12-15' not in s:
    s += '''
/* 2026-12-15 운영: 게시판·개인정보처리방침 */
.qt-empty{padding:56px 10px !important;color:var(--muted)}
.qt-zero{display:block;font-size:22px;line-height:1.45;color:#a6e07f;padding:8px 0 4px}
.bd-empty{padding:72px 20px;text-align:center;color:var(--ink-2);background:var(--off);border-top:2px solid var(--navy)}
.bd-empty a{color:var(--navy);font-weight:700}
.bd-meta{font-size:14.5px;color:var(--muted);margin-bottom:22px}
.bd-post h2+.bd-meta{margin-top:-4px}
.bd-img{width:auto;max-width:100%;height:auto;margin-bottom:24px}
.bd-body{color:var(--ink-2);overflow-wrap:anywhere}
.bd-back{margin-top:24px;text-align:center}
.bd-pages{display:flex;justify-content:center;gap:4px;margin-top:28px}
.bd-pages a{min-width:38px;height:38px;display:flex;align-items:center;justify-content:center;background:var(--off-2);font-weight:600;font-size:15px}
.bd-pages a.on{background:var(--navy);color:#fff}
.bd-post:first-child{margin-top:0}
.pt-logo.has{background:#fff;padding:8px}
.pt-logo.has img{max-width:100%;max-height:68px;object-fit:contain}
.pt-grid li:has(.has),.pt-grid li:has(p){border-style:solid;border-color:var(--line)}
.pt-grid li a{display:flex;flex-direction:column;align-items:center;gap:6px;width:100%}
.pt-grid li p{font-size:14px;color:var(--ink-2);margin-top:6px;line-height:1.6}
.ft-pv{color:rgba(255,255,255,.85);font-weight:600;text-decoration:underline;text-underline-offset:3px}
.pv-doc{max-width:860px;margin:0 auto;display:grid;gap:36px;color:var(--ink-2)}
.pv-doc h2{font-size:21px;font-weight:700;color:var(--navy);letter-spacing:-.04em;margin-bottom:10px}
.pv-doc ul{list-style:disc;padding-left:20px;margin-top:8px}
.pv-doc a{color:var(--navy);font-weight:700}
.pv-doc p+p{margin-top:8px}
.pv-date{font-size:15px;color:var(--muted)}
'''
    open(css, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
