#!/usr/bin/env python3
"""public/ 의 화면 파일을 한 파일로 합쳐요(미리보기·공유용). 주소는 #chat 처럼 # 방식으로 동작해요.
사용: python3 scripts/inline.py 출력파일.html [--offline-demo]
--offline-demo: 미리보기 아래에 '와이파이 끊기 (예시)' 버튼을 달아 줘요. 누르면 인터넷 연결 없음 화면이, 다시 누르면 원래 화면이 나와요.
"""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / "public"
html = (root / "index.html").read_text()
css = (root / "assets/app.css").read_text()
js = (root / "assets/en.js").read_text() + "\n" + (root / "assets/rich.js").read_text() + "\n" + (root / "assets/admin.js").read_text() + "\n" + (root / "assets/app.js").read_text()
if "--offline-demo" in sys.argv:
    hook = "setTimeout(bootDone,8000);\n(function(){S.offForce=true;const b=document.createElement('button');b.type='button';b.setAttribute('style','position:fixed;left:50%;bottom:calc(14px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:99999;padding:9px 16px;border-radius:999px;border:1px solid #DCE3F2;background:#fff;color:#111A33;font:600 13px system-ui,sans-serif;box-shadow:0 4px 16px rgba(0,0,0,.15)');const lab=()=>{b.textContent=S.off?'와이파이 다시 연결 (예시)':'와이파이 끊기 (예시)';};lab();b.onclick=()=>{S.off=!S.off;lab();render();};document.body.appendChild(b);})();"
    assert js.count("setTimeout(bootDone,8000);") == 1
    js = js.replace("setTimeout(bootDone,8000);", hook)
html = html.replace('<meta name="lago-router" content="path">\n', "")
html = html.replace('<link rel="stylesheet" href="/assets/app.css">', "<style>\n" + css + "</style>")
html = re.sub(r'<script defer src="/assets/[a-z]+\.js"></script>\n?', "", html)
html = html.replace("</body>", "<script>\n" + js + "</script>\n</body>")
pathlib.Path(sys.argv[1]).write_text(html)
