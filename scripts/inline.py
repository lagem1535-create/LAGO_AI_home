#!/usr/bin/env python3
"""public/ 의 화면 파일을 한 파일로 합쳐요(미리보기·공유용). 주소는 #chat 처럼 # 방식으로 동작해요.
사용: python3 scripts/inline.py 출력파일.html [--offline-demo]
--offline-demo: 미리보기 아래에 '와이파이 끊기', '404 화면', '권한 없음 화면' 예시 버튼을 달아 줘요. 누르면 그 화면이, 다시 누르면 원래 화면이 나와요.
"""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / "public"
html = (root / "index.html").read_text()
css = (root / "assets/app.css").read_text()
js = (root / "assets/en.js").read_text() + "\n" + (root / "assets/rich.js").read_text() + "\n" + (root / "assets/admin.js").read_text() + "\n" + (root / "assets/app.js").read_text()
if "--offline-demo" in sys.argv:
    hook = "setTimeout(bootDone,8000);\n(function(){S.offForce=true;const bar=document.createElement('div');bar.setAttribute('style','position:fixed;left:50%;bottom:calc(14px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:99999;display:flex;gap:8px;flex-wrap:wrap;justify-content:center;max-width:96vw');const bs=[];const st='padding:9px 14px;border-radius:999px;border:1px solid #DCE3F2;background:#fff;color:#111A33;font:600 13px system-ui,sans-serif;box-shadow:0 4px 16px rgba(0,0,0,.15)';const lab=()=>{bs.forEach(x=>{const on=x.k==='off'?S.off:S.errForce===x.k;x.b.textContent=x.k==='off'?(S.off?'와이파이 다시 연결 (예시)':'와이파이 끊기 (예시)'):(on?'원래 화면으로 (예시)':x.t);});};const add=(k,t,f)=>{const b=document.createElement('button');b.type='button';b.setAttribute('style',st);b.onclick=()=>{f();lab();render();};bs.push({k,t,b});bar.appendChild(b);};add('off','',()=>{S.off=!S.off;S.errForce='';});add('notfound','404 화면 보기 (예시)',()=>{S.off=false;S.errForce=S.errForce==='notfound'?'':'notfound';});add('noperm','권한 없음 화면 보기 (예시)',()=>{S.off=false;S.errForce=S.errForce==='noperm'?'':'noperm';});lab();document.body.appendChild(bar);})();"
    assert js.count("setTimeout(bootDone,8000);") == 1
    js = js.replace("setTimeout(bootDone,8000);", hook)
html = html.replace('<meta name="lago-router" content="path">\n', "")
html = html.replace('<link rel="stylesheet" href="/assets/app.css">', "<style>\n" + css + "</style>")
html = re.sub(r'<script defer src="/assets/[a-z]+\.js"></script>\n?', "", html)
html = html.replace("</body>", "<script>\n" + js + "</script>\n</body>")
pathlib.Path(sys.argv[1]).write_text(html)
