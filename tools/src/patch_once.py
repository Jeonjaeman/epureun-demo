# -*- coding: utf-8 -*-
# 2026-11-30 한 번만 실행: style.css 끝에 extra.css 붙이고 main.js 보강
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
css = os.path.join(R, 'b', 'css', 'style.css')
s = open(css, encoding='utf-8').read()
mark = '/* ================= 2026-11-30'
if mark in s:
    s = s[:s.index(mark)].rstrip() + '\n'
s += open(os.path.join(R, 'tools', 'src', 'extra.css'), encoding='utf-8').read()
s += open(os.path.join(R, 'tools', 'src', 'ref.css'), encoding='utf-8').read()
open(css, 'w', encoding='utf-8', newline='\n').write(s)

p = os.path.join(R, 'b', 'js', 'main.js')
s = open(p, encoding='utf-8').read()
a = """$$('a[href^="#"], a[href$=".html"]', mnav)"""
if a in s:
    s = s.replace(a, "$$('a[href]', mnav)")
a = "  /* ---------- video: keep poster if file missing ---------- */"
if '.qf-msg' not in s:
    assert a in s
    s = s.replace(a, """  /* ---------- 견적문의 폼 (시안: 실제 전송 없음) ---------- */
  var qf = $('.qf');
  if (qf) {
    var msg = $('.qf-msg', qf);
    qf.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = null;
      $$('[required]', qf).forEach(function (el) {
        var ok = el.type === 'checkbox' ? el.checked : !!el.value.trim();
        el.classList.toggle('is-err', !ok);
        if (!ok && !bad) bad = el;
      });
      if (bad) {
        msg.textContent = '표시(*)가 있는 항목을 확인해 주세요.';
        msg.classList.add('is-err');
        bad.focus();
        return;
      }
      msg.classList.remove('is-err');
      msg.textContent = '시안 단계라 실제 접수는 되지 않습니다. 오픈 때 접수 기능이 연결됩니다.';
    });
  }

  /* ---------- 주소의 #항목으로 들어왔을 때 위치 보정 ---------- */
  if (location.hash.length > 1 && doc.getElementById(location.hash.slice(1))) {
    window.addEventListener('load', function () {
      var t = doc.getElementById(location.hash.slice(1));
      if (t) t.scrollIntoView();
    });
  }

""" + a)
s = s.replace("nx.src = base + name + '.webp?v=2';", "nx.src = base + name + '.webp?v=3';")
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched')
