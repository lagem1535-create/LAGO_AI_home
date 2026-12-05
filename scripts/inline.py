#!/usr/bin/env python3
"""public/ 의 화면 파일을 한 파일로 합쳐요(미리보기·공유용). 주소는 #chat 처럼 # 방식으로 동작해요.
사용: python3 scripts/inline.py 출력파일.html [--offline-demo]
--offline-demo: 미리보기 왼쪽 가장자리에 작은 '예시' 탭을 달아 줘요. 누르면 '와이파이 끊기', '404 화면', '권한 없음 화면' 버튼이 펼쳐지고, 다시 누르면 원래 화면이 나와요.
"""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / "public"
html = (root / "index.html").read_text()
css = (root / "assets/app.css").read_text()
js = (root / "assets/en.js").read_text() + "\n" + (root / "assets/rich.js").read_text() + "\n" + (root / "assets/admin.js").read_text() + "\n" + (root / "assets/app.js").read_text()
if "--offline-demo" in sys.argv:
    hook = "setTimeout(bootDone,8000);\n(function(){S.offForce=true;const wrap=document.createElement('div');wrap.setAttribute('style','position:fixed;left:0;top:50%;transform:translateY(-50%);z-index:99999;display:flex;align-items:center;gap:8px');const tab=document.createElement('button');tab.type='button';tab.textContent='예시';tab.setAttribute('aria-label','예시 화면 메뉴');tab.setAttribute('style','width:34px;height:34px;margin-left:-6px;border-radius:50%;border:1px solid #DCE3F2;background:#fff;color:#111A33;font:700 11px system-ui,sans-serif;box-shadow:0 4px 14px rgba(0,0,0,.18);padding:0 0 0 6px');const panel=document.createElement('div');panel.hidden=true;panel.setAttribute('style','display:flex;flex-direction:column;gap:6px;padding:8px;border-radius:14px;background:#fff;border:1px solid #DCE3F2;box-shadow:0 8px 24px rgba(0,0,0,.2)');const bs=[];const st='padding:8px 12px;border-radius:999px;border:1px solid #DCE3F2;background:#fff;color:#111A33;font:600 12.5px system-ui,sans-serif;text-align:left;white-space:nowrap';const lab=()=>{bs.forEach(x=>{const on=x.k==='off'?S.off:S.errForce===x.k;x.b.textContent=x.k==='off'?(S.off?'와이파이 다시 연결':'와이파이 끊기'):(on?'원래 화면으로':x.t);});};const add=(k,t,f)=>{const b=document.createElement('button');b.type='button';b.setAttribute('style',st);b.onclick=()=>{f();lab();render();};bs.push({k,t,b});panel.appendChild(b);};add('off','',()=>{S.off=!S.off;S.errForce='';});add('notfound','404 화면',()=>{S.off=false;S.errForce=S.errForce==='notfound'?'':'notfound';});add('noperm','권한 없음(403) 화면',()=>{S.off=false;S.errForce=S.errForce==='noperm'?'':'noperm';});const hd=document.createElement('div');hd.textContent='예시 (미리보기 전용)';hd.setAttribute('style','font:700 11px system-ui,sans-serif;color:#667;padding:0 4px 2px');panel.insertBefore(hd,panel.firstChild);tab.onclick=()=>{panel.hidden=!panel.hidden;};lab();wrap.appendChild(tab);wrap.appendChild(panel);document.body.appendChild(wrap);})();"
    assert js.count("setTimeout(bootDone,8000);") == 1
    js = js.replace("setTimeout(bootDone,8000);", hook)
html = html.replace('<meta name="lago-router" content="path">\n', "")
html = html.replace('<link rel="stylesheet" href="/assets/app.css">', "<style>\n" + css + "</style>")
html = re.sub(r'<script defer src="/assets/[a-z]+\.js"></script>\n?', "", html)
html = html.replace("</body>", "<script>\n" + js + "</script>\n</body>")
pathlib.Path(sys.argv[1]).write_text(html)
