# 연구실 홈페이지

## 로컬 확인
    python build.py
    python -m http.server 8000 -d dist     # http://localhost:8000

## Cloudflare Pages 배포 (권장: GitHub 연동)
1. 이 폴더를 GitHub 저장소로 push (assets/img 포함)
2. Cloudflare 대시보드 → Workers & Pages → Create → Pages → Connect to Git
3. Build command: `python build.py` / Output directory: `dist`
   (환경변수 `PYTHON_VERSION=3.11` 추가)
4. 배포 후 프로젝트 → Custom domains → 내 도메인 추가 (Cloudflare DNS면 자동 설정)
5. `content/site.json`의 `domain`을 실제 도메인으로 변경

이후엔 JSON 수정 → push 하면 자동 배포됩니다.
