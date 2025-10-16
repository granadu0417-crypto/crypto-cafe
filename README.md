# 🪙 크립토 카페 - 암호화폐 정보 플랫폼

매일 업데이트되는 암호화폐 전문 분석 커뮤니티 플랫폼

## 📋 프로젝트 개요

**목표**: ClaudeMAX 구독을 활용하여 API 비용 없이 매일 전문적인 암호화폐 분석 콘텐츠를 생성하고 제공

**특징**:
- ✅ 매일 자동 업데이트되는 코인별 분석
- ✅ AI 전문가(AI 뽀삐)의 투명한 정보 제공
- ✅ SEO 최적화로 자연 유입 유도
- ✅ 댓글 시스템으로 사용자 질문 수집
- ✅ 수익화: Google AdSense, 거래소 제휴 마케팅

## 🚀 빠른 시작

### 1. 필수 프로그램 설치

```bash
# Hugo 설치 (Windows)
# https://gohugo.io/installation/windows/ 에서 다운로드

# Python 패키지 설치
pip install requests
```

### 2. 매일 콘텐츠 생성 방법 (5분 소요)

**Step 1: Python 스크립트 실행**
```bash
cd scripts
python generate_bitcoin_local.py
```

**Step 2: 생성된 프롬프트 확인**
- `scripts/prompt_for_claude.txt` 파일을 엽니다
- 전체 내용을 복사합니다

**Step 3: ClaudeMAX에서 분석 생성**
- https://claude.ai 접속
- 복사한 프롬프트를 붙여넣고 실행
- Claude의 응답 전체를 복사합니다

**Step 4: 마크다운 파일에 붙여넣기**
- `content/bitcoin/YYYY-MM-DD-bitcoin-daily.md` 파일을 엽니다
- `<!-- 여기에 ClaudeMAX 응답을 붙여넣으세요 -->` 부분에 붙여넣기
- 저장합니다

**Step 5: Hugo로 사이트 빌드**
```bash
hugo
```

### 3. 로컬 테스트

```bash
# 개발 서버 실행
hugo server -D

# 브라우저에서 http://localhost:1313 접속
```

## 📁 프로젝트 구조

```
crypto-cafe/
├── config.toml              # Hugo 설정
├── content/                 # 콘텐츠 폴더
│   ├── _index.md           # 홈페이지
│   ├── about.md            # 소개 페이지
│   ├── bitcoin/            # 비트코인 분석
│   │   └── 2025-10-16-bitcoin-daily.md
│   └── ethereum/           # 이더리움 분석 (예정)
├── layouts/                 # HTML 템플릿
│   ├── _default/
│   │   ├── baseof.html     # 기본 레이아웃
│   │   ├── list.html       # 목록 페이지
│   │   └── single.html     # 단일 페이지
│   └── partials/
│       ├── header.html     # 헤더
│       └── footer.html     # 푸터
├── static/                  # 정적 파일
│   └── css/
│       └── style.css       # 메인 CSS
├── scripts/                 # 자동화 스크립트
│   ├── generate_bitcoin_local.py  # 비트코인 콘텐츠 생성기
│   └── prompt_for_claude.txt      # 생성된 프롬프트
└── public/                  # 빌드 결과 (Hugo가 생성)
```

## 🎯 콘텐츠 생성 프로세스

### 자동화 흐름

1. **실시간 데이터 수집**
   - CoinGecko API로 비트코인 가격, 변동률, 시가총액 가져오기
   
2. **프롬프트 생성**
   - 현재 시장 데이터를 포함한 전문적 프롬프트 자동 생성
   
3. **ClaudeMAX 활용**
   - 사용자가 Claude.ai에 프롬프트 복붙 (API 비용 $0)
   
4. **콘텐츠 완성**
   - AI 응답을 마크다운 파일에 붙여넣기
   
5. **사이트 배포**
   - Cloudflare Pages에 자동 배포

## 🌐 배포 (Cloudflare Pages)

### GitHub 연동 방법

1. **GitHub Repository 생성**
```bash
git init
git add .
git commit -m "Initial commit: Crypto Cafe platform"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/crypto-cafe.git
git push -u origin main
```

2. **Cloudflare Pages 설정**
- Cloudflare 대시보드 → Workers & Pages
- "Create application" → "Pages" → "Connect to Git"
- Repository 선택: `crypto-cafe`
- Build settings:
  - **Framework preset**: Hugo
  - **Build command**: `hugo`
  - **Build output directory**: `public`
- "Save and Deploy"

3. **자동 배포 설정 완료!**
- 이제 GitHub에 push하면 자동으로 사이트가 업데이트됩니다

## 💡 매일 업데이트 루틴

### 방법 1: 수동 (5분/일)
```bash
# 1. 스크립트 실행
cd scripts && python generate_bitcoin_local.py

# 2. ClaudeMAX에서 분석 생성 (복붙)
# 3. 마크다운 파일에 붙여넣기
# 4. Git에 push
git add .
git commit -m "Add Bitcoin analysis for $(date +%Y-%m-%d)"
git push
```

### 방법 2: GitHub Actions 자동화 (나중에)
- API 비용이 발생하지 않는 방법으로 완전 자동화 가능
- 스케줄러로 매일 자동 실행 설정

## 📊 수익화 전략

### 1단계: 트래픽 확보 (0-3개월)
- 매일 꾸준한 콘텐츠 업데이트
- SEO 최적화로 검색 유입 증가
- 소셜 미디어 공유

### 2단계: AdSense 적용 (3-6개월)
- Google AdSense 신청 및 승인
- 적절한 광고 배치

### 3단계: 제휴 마케팅 (6개월+)
- 암호화폐 거래소 제휴 링크
- 월렛, 보안 제품 제휴

## 🔧 향후 개선 사항

### 단기 (1-2주)
- [ ] 이더리움 분석 추가
- [ ] Google Forms 오류 신고 연동
- [ ] Utterances 댓글 시스템 활성화
- [ ] 소셜 공유 버튼 추가

### 중기 (1-3개월)
- [ ] 주요 알트코인 10개 추가
- [ ] 주간 요약 콘텐츠
- [ ] 실시간 가격 위젯
- [ ] 모바일 앱 (PWA)

### 장기 (3-6개월)
- [ ] 사용자 맞춤 알림
- [ ] 포트폴리오 트래킹
- [ ] 프리미엄 콘텐츠
- [ ] 커뮤니티 기능 강화

## ⚠️ 중요 사항

### 법적 준수
- ✅ 투자 권유 절대 금지
- ✅ 모든 콘텐츠는 "정보 제공 목적"임을 명시
- ✅ AI 생성 콘텐츠임을 투명하게 표시
- ✅ 강력한 면책 조항 포함

### 품질 관리
- ✅ 할루시네이션 방지: 구체적 수치보다 일반적 범위 사용
- ✅ 날짜 정확성: 자동 날짜 삽입으로 오류 방지
- ✅ 데이터 검증: 실시간 API 데이터 사용

## 🤝 기여 및 피드백

오류 발견이나 개선 제안이 있으시면:
- GitHub Issues
- 사이트 내 오류 신고 폼

## 📜 라이선스

본 프로젝트는 개인 학습 및 정보 제공 목적으로 제작되었습니다.

---

**제작**: 2025년 10월 15일  
**최종 업데이트**: 2025년 10월 16일  
**플랫폼**: Hugo + Cloudflare Pages  
**AI**: Claude (Anthropic)
