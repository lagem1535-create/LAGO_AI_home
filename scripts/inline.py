#!/usr/bin/env python3
"""public/ 의 화면 파일을 한 파일로 합쳐요(미리보기·공유용). 주소는 #chat 처럼 # 방식으로 동작해요.
사용: python3 scripts/inline.py 출력파일.html [--offline-demo]
--offline-demo: 미리보기 처음에 '인터넷 연결 없음' 화면을 잠시(약 9초) 보여 줘요(화면을 누르면 바로 넘어가요).
"""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / "public"
html = (root / "index.html").read_text()
css = (root / "assets/app.css").read_text()
js = (root / "assets/en.js").read_text() + "\n" + (root / "assets/rich.js").read_text() + "\n" + (root / "assets/admin.js").read_text() + "\n" + (root / "assets/app.js").read_text()
if "--offline-demo" in sys.argv:
    hook = "setTimeout(bootDone,8000);\nif(!S.user){S.off=true;render();let d=0;const end=()=>{if(d)return;d=1;S.off=false;render();};setTimeout(end,9000);document.addEventListener('click',end,{once:true});}"
    assert js.count("setTimeout(bootDone,8000);") == 1
    js = js.replace("setTimeout(bootDone,8000);", hook)
html = html.replace('<meta name="lago-router" content="path">\n', "")
html = html.replace('<link rel="stylesheet" href="/assets/app.css">', "<style>\n" + css + "</style>")
html = re.sub(r'<script defer src="/assets/[a-z]+\.js"></script>\n?', "", html)
html = html.replace("</body>", "<script>\n" + js + "</script>\n</body>")
pathlib.Path(sys.argv[1]).write_text(html)
