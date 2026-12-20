# 연구실 홈페이지 — AI 작업 규칙

Cloudflare Pages에 올리는 정적 사이트. 빌드 도구는 Python 표준 라이브러리뿐(npm/프레임워크 없음).

## 구조
- `content/*.json` — **모든 내용은 여기서만 수정**. site(이름·연락처·메뉴·홈 3축 문구), people(교수·학생), research, projects, publications
- `assets/style.css` — 디자인 전체 (다크모드 자동)
- `build.py` — JSON → `dist/` HTML 생성. 레이아웃/페이지 구조를 바꿀 때만 수정
- `dist/` — 생성물. 직접 수정 금지, Pages가 배포하는 폴더

## 작업 방법
1. 내용 변경 → 해당 JSON 수정 → `python build.py` → `dist/` 확인
2. 새 페이지 → `content/`에 JSON 추가, `build.py`에 write() 블록 추가, `site.json`의 nav에 등록
3. 사진은 `assets/img/`에 넣고 people.json의 photo에 `/assets/img/파일명`
4. 논문은 year 필드로 자동 그룹화
5. 디자인은 기존 Google Sites(EMODAL)를 그대로 재현한 것. 폰트(Bitter/Montserrat/Playfair/Open Sans)는 Google Fonts 사용. 그 외 라이브러리·JS는 추가하지 않는다
6. research.json의 videos는 YouTube 영상 ID 목록

## 배포
`python build.py` 후 `dist/`를 Cloudflare Pages에 배포. 자세한 건 README.md.

## 출처
https://sites.google.com/view/emodal (구 Google Sites)에서 복사한 내용. 도메인: nyang.download

