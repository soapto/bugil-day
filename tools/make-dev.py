#!/usr/bin/env python3
"""index.html에서 개발자 테스트 페이지(dev.html)를 만든다.

게임 코드는 index.html 하나뿐이고, dev.html은 맨 앞에 DEV_MODE 표시만 붙인 복사본이다.
index.html을 고친 뒤에는 이 스크립트를 다시 돌려야 dev.html에도 반영된다.

    python3 tools/make-dev.py
"""
from pathlib import Path

root = Path(__file__).resolve().parent.parent
src = (root / "index.html").read_text(encoding="utf-8")

marker = "<script>\n{\nconst $=s=>document.querySelector(s);"
assert src.count(marker) == 1, "게임 코드 시작 위치를 찾지 못함"
out = src.replace(marker, "<script>window.DEV_MODE=1</script>\n" + marker, 1)
out = out.replace("<head>", '<head>\n<meta name="robots" content="noindex,nofollow">', 1)

(root / "dev.html").write_text(out, encoding="utf-8")
print("dev.html 만듦")
