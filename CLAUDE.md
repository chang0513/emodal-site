# 연구실 홈페이지 — AI 작업 규칙

Cloudflare Pages에 올리는 정적 사이트. 현재 빌드는 Python 표준 라이브러리만 사용(npm/프레임워크 없음). 필요하면 외부 라이브러리를 도입해도 된다.

## 구조
- `content/*.json` — **모든 내용은 여기서만 수정**. site(이름·연락처·메뉴·홈 3축 문구), people(교수·학생), research, projects, publications
- `assets/style.css` — 디자인 전체 (다크모드 자동)
- `build.py` — JSON → `dist/` HTML 생성. 레이아웃/페이지 구조를 바꿀 때만 수정
- `dist/` — 생성물. 직접 수정 금지, Pages가 배포하는 폴더

## 작업 방법
1. 내용 변경 → 해당 JSON 수정 → `python build.py` → `dist/` 확인
2. 새 페이지 → `content/`에 JSON 추가, `build.py`에 write() 블록 추가, `site.json`의 nav에 등록
3. 사진은 `assets/img/`에 넣고 people.json의 photo에 `/assets/img/파일명`
4. publications.json은 섹션 2개로 구성(각 섹션은 인용문 문자열 목록, 최신순). `S. G. Min`은 자동으로 굵게 표시됨
   - 1번 "International Journal": **전체 논문**(IEEE Transactions + IEEE Access + JESTPE 등 모두)
   - 2번 "IEEE Transactions (Full-Length Papers, 8+ Pages)": 1번 중 **IEEE Transactions 논문만 다시 모아 보여주는 부분집합**. 원본 사이트 기준으로 민선기 교수가 단독 제1저자 또는 단독 교신저자인 논문만 들어가며, 현재 1번의 Transactions 31편 중 28편(공저로만 참여한 3편은 제외)
   - 새 논문 추가 시: 항상 1번에 추가하고, IEEE Transactions이면서 위 조건에 맞으면 2번에도 같은 문장으로 추가. 두 목록의 순서와 문장은 항상 일치시킬 것
5. 디자인은 기존 Google Sites(EMODAL)를 그대로 재현한 것. 폰트(Bitter/Montserrat/Playfair/Open Sans)는 Google Fonts 사용. 외부 라이브러리·CDN·JS는 필요하면 자유롭게 써도 된다(사용자 허락). 다만 기존 디자인을 해치지 않게 하고, npm 패키지를 쓰면 빌드 방식(Cloudflare 빌드 명령)도 함께 바꾼다
6. research.json의 videos는 YouTube 영상 ID 목록

## 배포
`python build.py` 후 `dist/`를 Cloudflare Pages에 배포. 자세한 건 README.md.

## 출처
https://sites.google.com/view/emodal (구 Google Sites)에서 복사한 내용. 도메인: nyang.download

