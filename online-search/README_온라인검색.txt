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

──────────────── V6 고덕지도 자동차 경로 연결 ────────────────
기존 V4/V5 검색 서버를 그대로 사용합니다. 새 서버를 추가로 만들 필요가 없습니다.
기존 서버의 online-search/server.py를 V6로 교체하여 재배포하세요.
1. https://lbs.amap.com/ 에서 개발자 가입/인증 후 Web服务 API 유형 Key 발급.
2. Render Web Service → Environment:
   AMAP_WEB_SERVICE_KEY = 고덕지도 Web服务 API Key
   HIKING_SEARCH_CODE = 기존 비밀 접속 코드 유지
   HIKING_ALLOWED_ORIGIN = 실제 정적 홈페이지 HTTPS 원본 주소 유지
   HIKING_DRIVE_DAILY_LIMIT = 20 (기본 자동차 경로 조회 요청 일일 한도, 프로세스 재시작 시 초기화)
   OPENAI_API_KEY는 기존 신규 산행정보 실시간 검색에만 필요하며 자동차 거리 계산에는 불필요.
   고덕지도 키는 서버에만 설정하며 GitHub, HTML, 단체방에 노출하지 마세요.
3. 공지 앱의 신규 장소 검색 설정에 기존 서버 주소와 접속 코드 입력 후 저장 → 무료 연결 확인.
   고덕지도 API가 설정되었다는 표시만 확인하며 실제 호출 권한·요금은 경로 조회 시 확인.
4. 출발지 주소 설정: 기본 표기는 첸청 68동(집합장소)입니다.
   중국어 정식 주소는 아직 확인되지 않았으므로 임의 입력하지 않았습니다.
   고덕지도에서 건물이나 주차장 핀을 정확하게 찾아 주소 또는 GCJ-02 경도,위도를 등록하세요.
   주소 검색이 건물/문패 수준으로 유일하게 매칭되지 않으면 좌표 입력이 필요합니다.
   고덕지도 목적지도 정확한 POI가 하나로 일치하지 않으면 기존 목적지 좌표 입력란을 사용하세요.
   조회된 출발지와 목적지명을 화면에서 확인하세요. 출발지 정보는 기기에 저장되고 조회 시 서버/고덕지도에 전송됩니다.
5. 결과는 API 추천 자동차 경로 1개, 편도 거리(m → km) 및 예상 소요시간(초 → 분)입니다.
   조회 당시 교통 기준이며 산행 당일 교통 상황에 따라 달라집니다.
   실측 경로가 없을 때는 미조회로 표시하며 공지에 임의 수치를 넣지 않습니다.
   동일 경로의 서버 결과는 5분간 캐시합니다. 주소/POI 조회 + 경로 요청은 최대 3 API 호출이며, 좌표 두 개가 있으면 경로 요청만 합니다.
6. API 비용: 고덕지도 공식 안내에 따르면 기초 API 무료 할당량은 인증 유형과 서비스별로 다릅니다.
   초과 사용은 추가 구매가 필요할 수 있습니다. 계정의 현재 할당량, 권한 및 결제 기준을 확인하세요.
   https://lbs.amap.com/pages/advantage
   https://lbs.amap.com/upgrade
   공식 개발 문서:
   https://lbs.amap.com/api/webservice/guide/api/georegeo
   https://lbs.amap.com/api/webservice/guide/api/search/
   https://lbs.amap.com/api/webservice/guide/api/direction/
   자동 계산은 검색 시점에 실행, 타이핑마다 호출하지 않습니다.
   API 키 및 정확한 시작점 미제공으로 실제 API 테스트는 하지 않았고 응답 모의 테스트를 완료했습니다.
