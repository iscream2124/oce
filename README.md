# MinerU OCR 웹 서비스

MinerU를 사용한 OCR 웹 서비스입니다. PDF와 이미지 파일에서 텍스트를 추출할 수 있습니다.

## 🚀 기능

- 📄 PDF 텍스트 추출
- 🖼️ 이미지 OCR (PNG, JPG, JPEG)
- 🧮 수식 인식
- 📊 테이블 인식
- 🌐 다국어 지원 (한국어, 영어, 중국어, 일본어)
- 📦 결과 파일 ZIP 다운로드

## 📋 요구사항

- Python 3.9+
- MinerU
- Streamlit

## 🛠️ 설치 및 실행

### 로컬 실행

1. 저장소 클론
```bash
git clone <repository-url>
cd ocr
```

2. 의존성 설치
```bash
pip install -r requirements.txt
```

3. 애플리케이션 실행
```bash
streamlit run app.py
```

### Cafe24 호스팅

1. **파일 업로드**
   - 모든 파일을 Cafe24 호스팅 계정에 업로드
   - `app.py`, `requirements.txt`, `Procfile`, `runtime.txt` 포함

2. **Python 환경 설정**
   - Cafe24 관리자 페이지에서 Python 3.9 환경 활성화
   - `requirements.txt`에 명시된 패키지들 자동 설치

3. **애플리케이션 시작**
   - `Procfile`에 정의된 명령어로 자동 실행
   - 포트 8501에서 Streamlit 서버 시작

## 📁 파일 구조

```
ocr/
├── app.py                 # 메인 Streamlit 애플리케이션
├── requirements.txt       # Python 패키지 의존성
├── Procfile              # Cafe24 배포 설정
├── runtime.txt           # Python 버전 지정
├── .streamlit/
│   └── config.toml       # Streamlit 설정
└── README.md             # 프로젝트 문서
```

## 🔧 설정

### Streamlit 설정 (`.streamlit/config.toml`)
- 포트: 8501
- CORS 비활성화
- XSRF 보호 비활성화
- 사용 통계 수집 비활성화

### Cafe24 특별 고려사항
- CPU 기반 처리 (GPU 사용 불가)
- 메모리 제한 고려
- 파일 업로드 크기 제한
- 처리 시간 제한

## 📖 사용법

1. **파일 업로드**: PDF, PNG, JPG, JPEG 파일 업로드
2. **설정 조정**: 사이드바에서 언어와 파싱 방법 선택
3. **처리 시작**: "파일 처리 시작" 버튼 클릭
4. **결과 다운로드**: 처리 완료 후 결과 파일 다운로드

## ⚠️ 주의사항

- 파일 크기는 10MB 이하로 제한
- 처리 시간은 파일 크기와 복잡도에 따라 달라짐
- CPU 기반 처리로 인한 속도 제한
- 대용량 파일의 경우 처리 시간이 오래 걸릴 수 있음

## 🐛 문제 해결

### 일반적인 문제들

1. **메모리 부족 오류**
   - 파일 크기를 줄이거나
   - 한 번에 하나의 파일만 처리

2. **처리 시간 초과**
   - 더 작은 파일로 테스트
   - 복잡한 PDF의 경우 페이지 수 제한

3. **패키지 설치 오류**
   - Python 버전 확인 (3.9+ 필요)
   - `pip install --upgrade pip` 실행

## 📞 지원

문제가 발생하면 이슈를 등록하거나 개발자에게 문의하세요.

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.
