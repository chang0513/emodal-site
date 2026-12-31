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
   - 2번 "IEEE Transactions (Full-Length Papers, 8+ Pages)": 1번 중 **IEEE Transactions 논문만 다시 모아 보여주는 부분집합**. **민선기 교수가 제1저자이거나 교신저자인 논문만** 들어감(사용자 확인). 현재 1번의 Transactions 31편 중 28편이며, 민 교수가 중간 저자인 3편은 제외. (화면에 쓰는 설명 문구는 교수님 메일 원문 "Only sole first-author or sole corresponding-author publications are included."를 그대로 사용 중)
   - 새 논문 추가 시: 항상 1번에 추가하고, IEEE Transactions이면서 민 교수가 제1저자 또는 교신저자이면 2번에도 같은 문장으로 추가. 두 목록의 순서와 문장은 항상 일치시킬 것
5. 디자인은 기존 Google Sites(EMODAL)를 그대로 재현한 것. 폰트(Bitter/Montserrat/Playfair/Open Sans)는 Google Fonts 사용. 단 **원본 폰트를 고집할 필요는 없음(사용자 확인)** — 보기 나쁘거나 문제가 생기면 다른 폰트로 바꿔도 된다(예: Playfair 굵은체의 `&`가 장식체로 나와 `.amp`로 임시 대체한 상태). 외부 라이브러리·CDN·JS는 필요하면 자유롭게 써도 된다(사용자 허락). 다만 기존 디자인을 해치지 않게 하고, npm 패키지를 쓰면 빌드 방식(Cloudflare 빌드 명령)도 함께 바꾼다
   - **SEO 목적으로 화면에 보이는 글을 추가하지 말 것(사용자 지시, 2026-12-31)**. 검색 노출용 문구(한글 교수명·학교명 등)는 `<title>`, meta description, JSON-LD(site.json의 `seo`·`name_kr`·`alt_names`) 같은 보이지 않는 곳에만 넣는다
6. research.json의 videos는 YouTube 영상 ID 목록
7. **새 논문 추가 요청 (IEEE Xplore 인용문을 붙여넣어 줌)** — 기존 양식으로 변환해서 publications.json에 추가:
   - 형식: `저자들, "제목," 학술지명, doi: 10.xxxx/....` (vol/no/pp가 있으면 `vol. 13, pp. 1-10, 2025.` 형태로 기존 항목 참고)
   - 붙여넣은 글의 `in ` (예: `in IEEE Access`)과 `keywords: {...}` 줄은 삭제
   - 저자 마지막 앞에 `and` (예: `A, B, C, and S. G. Min`, 2명이면 `A and S. G. Min`)
   - 제목은 문장형(첫 글자만 대문자, 약어·고유명사 대문자 유지). 붙여넣은 Title Case를 그대로 쓰지 말 것
   - 위치: 맨 위(최신순, DOI 번호가 클수록 최신). 항상 International Journal에 추가하고, IEEE Transactions이면서 민 교수가 제1저자이거나 교신저자이면 Transactions 섹션에도 (**마지막 저자 = 교신저자**, 사용자 확인됨) 같은 문장으로 추가
   - 추가 후 `python build.py`로 두 섹션 개수와 순서를 확인하고 push

## 배포
`python build.py` 후 `dist/`를 Cloudflare Pages에 배포. 자세한 건 README.md.

## 출처
https://sites.google.com/view/emodal (구 Google Sites)에서 복사한 내용. 도메인: emodal.kr (가비아 등록, 네임서버는 Cloudflare. 2026-12-31 연결. 예전 nyang.download는 사이트와 완전히 분리함 — 리디렉션 없음)

## 향후 계획: 홈페이지 전면 개편 (참고용, 지금 진행하지 않음)
민선기 교수님이 2026-12-20 메일(제목 "홈페이지 Publication 파트 수정")에 남긴 P.S. 내용:
- 현재 계획 중인 로봇 액추에이터 연구가 고도화되어 가시적인 성과가 나오기 시작할 즈음에, 홈페이지를 지금과는 다른 수준으로 세련되게 **전면 개편**할 필요가 있다고 보심.
- 현재 홈페이지는 디자인 측면에서 특색이나 세련미가 다소 부족해 보인다는 평가.
- 요즘은 AI로 홈페이지 디자인·구축을 100% 할 수 있으니, AI를 최대한 활용해 완성도 높은 홈페이지를 만들어 보자는 방향.
- **당장 진행할 사항은 아니며** 우선 참고만 해 두라고 하심. 지시가 있기 전에는 현재 디자인(기존 Google Sites 재현)을 유지할 것.

개편 때 고려할 것:
- 현재 사이트는 원본 Google Sites를 그대로 재현한 상태라 디자인 변경은 `assets/style.css`와 `build.py`의 레이아웃 부분만 손보면 되고, 내용은 `content/*.json`이라 그대로 재사용 가능.
- 도메인은 2026-12-31 emodal.kr로 이미 교체 완료(Search Console에 도메인 속성 emodal.kr 등록·사이트맵 제출 완료. 소유권 확인용 TXT 레코드 google-site-verification은 Cloudflare DNS에 있으니 지우지 말 것).
- 개편 후에도 SEO 설정(제목·설명·JSON-LD, 사이트맵)과 논문 두 섹션 구조는 유지할 것.

