V4 실시간 인터넷 검색 서버 (선택)
1. 기존 GitHub 저장소에 notice.html과 online-search/ 폴더를 업로드합니다.
2. Render → New → Web Service → 기존 GitHub 저장소 선택.
   Root Directory: online-search
   Runtime: Python 3
   Build Command: python -m py_compile server.py
   Start Command: python server.py
   Free 인스턴스가 제공되면 선택 가능. 유휴 상태에서 중지되어 첫 검색이 늦을 수 있습니다.
3. Environment 변수 설정:
   OPENAI_API_KEY = 개인 OpenAI API 키 (웹 검색 지원, API 결제 필요)
   HIKING_SEARCH_CODE = 직접 정한 길고 무작위인 비밀 접속 코드
   HIKING_ALLOWED_ORIGIN = https://jinhua-hiking.onrender.com (실제 사이트 주소와 일치)
   OPENAI_MODEL = gpt-6.1-terra (기본값, 계정에 사용 가능한 웹 검색 지원 모델 지정)
   HIKING_DAILY_LIMIT = 10 (기본값, 서버 프로세스 재시작 시 초기화)
   키 발급: https://platform.openai.com/api-keys
   요금: https://openai.com/api/pricing/
4. 배포 완료 후 Web Service의 HTTPS 주소를 공지 앱의 신규 장소 검색 설정에 넣습니다.
   동일 접속 코드를 입력 → 검색 서버 설정 저장 → 검색 서버 연결 확인 (무료).
   연결 확인은 서버에 환경 변수가 등록되었는지 확인하며 API 결제/모델 권한은 유료 검색 시 확인됩니다.
5. 장소명을 중국어로 입력 → 산행장소 검색 완료 · 자동 입력.
   동일 장소 자료를 최대 7일간 메모리 캐시하여 비용을 줄입니다 (재시작하면 초기화).
   웹 검색 지원 OpenAI Responses API를 호출해 중국 인터넷 자료를 찾고 한국어로 정리합니다.
   반환하는 각 필드의 출처 URL이 실제 검색 응답에 있는지 비교합니다. 출처가 없거나 장소가 불확실하면
   적용하지 않습니다. 모델이 출처 내용을 잘못 이해할 수 있으니 실제 내용은 출발 전 확인하세요.
6. 비용: 정적 사이트/등록자료/연결확인은 API 무료. 실시간 검색은 별도 API 결제 필요
   (ChatGPT Plus와 별도). 웹 검색 호출당 약 $0.01 + 모델 입력·출력 토큰 비용 (2026-12-26 안내 기준).
   코드에서 웹 검색 도구 호출을 최대 4회로 제한: 도구 비용 최대 약 $0.04/검색 + 모델 토큰 비용.
   실제 비용은 모델, 검색 자료 길이, 최신 요금에 따라 달라집니다. API 사용 한도 설정을 권장합니다.
   일일 제한은 프로세스 재시작 시 초기화되므로 절대 비용 상한이 아닙니다.
   API 키는 서버 환경 변수에만 저장하고 GitHub에 공개하지 마세요.
   검색 코드는 신뢰하는 사용자에게만 공유하세요. 공지 복사 내용에는 포함되지 않습니다.
