# -*- coding: utf-8 -*-
# 2026-12-15 한 번만 실행: 자주 묻는 질문, h1 정리, 페이지별 검색 데이터
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def patch(rel, pairs):
    p = os.path.join(R, rel)
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (rel, s.count(a), a[:80])
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)


patch('tools/build_b.py', [
    ("import json, os, re, html\n", "import json, os, re, html\nfrom faq import FAQ\n"),
    ("V_CSS, V_JS, V_IMG = 8, 9, 4", "V_CSS, V_JS, V_IMG = 9, 9, 4"),
    ('''    <h1 id="pg-h"><span class="pg-en">{EN.get(title, 'Community').upper()}</span>{e(title)}</h1>''',
     '''    <span class="pg-en">{EN.get(title, 'Community').upper()}</span>
    <h1 id="pg-h">{e(title)}</h1>'''),
    ('''lambda m: '<h1 id="pg-h"><span class="pg-en">%s</span>%s</h1>' % (EN.get(m.group(1), '').upper(), m.group(1))''',
     '''lambda m: '<span class="pg-en">%s</span>\\n    <h1 id="pg-h">%s</h1>' % (EN.get(m.group(1), '').upper(), m.group(1))'''),
    ("def process(steps, lead, off=True):",
     '''def faq(key, off=False):
    li = ''.join('<div data-reveal><dt>%s</dt><dd>%s</dd></div>' % (e(q), e(a)) for q, a in FAQ[key])
    return f\'\'\'<section class="sub-sec{' sec-off' if off else ''}" id="faq"><div class="wrap sub-grid">
  <h2 class="sub-title" data-reveal><span class="cap">FAQ</span>자주 묻는 질문</h2>
  <dl class="faq">{li}</dl>
</div></section>\'\'\'


def process(steps, lead, off=True):'''),
    ("           '{{QUOTE}}': quote_main,", "           '{{FAQ:service}}': lambda: faq('service', off=True), '{{QUOTE}}': quote_main,"),
    ("            process(p['steps'], p['steps_lead']),\n            cta()])", "            process(p['steps'], p['steps_lead']),\n            faq(key),\n            cta()])"),
    ("'전화 한 통으로 주문하실 수 있습니다.'),\n        cta()])", "'전화 한 통으로 주문하실 수 있습니다.'),\n        faq('supplies'),\n        cta()])"),
    ("tabs, body, cta()])", "tabs, body, *([faq('quote')] if slug == 'quote' else []), cta()])"),
])
patch('tools/src/service.main.html', [('{{PROCESS}}\n', '{{PROCESS}}\n{{FAQ:service}}\n')])
p = os.path.join(R, 'tools/src/ref.css')
s = open(p, encoding='utf-8').read()
s += '''
/* 자주 묻는 질문 */
.faq{margin:0;border-top:2px solid var(--navy)}
.faq>div{padding:26px 0;border-bottom:1px solid var(--line)}
.faq dt{position:relative;padding-left:34px;font-size:20px;font-weight:700;letter-spacing:-.04em;color:var(--navy);line-height:1.45}
.faq dt::before{content:"Q";position:absolute;left:0;top:0;font-family:var(--en);font-weight:700;color:var(--label)}
.faq dd{margin:10px 0 0;padding-left:34px;color:#444;font-size:17px;line-height:1.8}
html.js .subvis .wrap>*:nth-child(4){animation-delay:.24s}
@media (max-width:767px){.faq dt{font-size:17px;padding-left:26px}.faq dd{font-size:15.5px;padding-left:26px}.faq>div{padding:20px 0}}
'''
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
