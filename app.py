import streamlit as st
import subprocess
import os
import tempfile
import shutil
from pathlib import Path
import zipfile
import time

# 페이지 설정
st.set_page_config(
    page_title="MinerU OCR 서비스",
    page_icon="📄",
    layout="wide"
)

# 제목
st.title("📄 MinerU OCR 서비스")
st.markdown("PDF, 이미지 파일을 업로드하여 텍스트를 추출하세요.")

# 사이드바 설정
st.sidebar.header("설정")

# 언어 선택
language = st.sidebar.selectbox(
    "언어 선택",
    ["korean", "en", "ch", "japan"],
    index=0,
    help="OCR 정확도를 높이기 위해 문서의 언어를 선택하세요."
)

# 파싱 방법 선택
method = st.sidebar.selectbox(
    "파싱 방법",
    ["auto", "txt", "ocr"],
    index=0,
    help="auto: 자동 감지, txt: 텍스트 추출, ocr: OCR 사용"
)

# 수식 파싱 옵션
formula_parsing = st.sidebar.checkbox("수식 파싱", value=True)
table_parsing = st.sidebar.checkbox("테이블 파싱", value=True)

# 파일 업로드
uploaded_files = st.file_uploader(
    "파일을 업로드하세요",
    type=['pdf', 'png', 'jpg', 'jpeg'],
    accept_multiple_files=True,
    help="PDF, PNG, JPG, JPEG 파일을 지원합니다."
)

def process_file(file, output_dir, lang, method, formula, table):
    """파일을 처리하는 함수"""
    try:
        # 임시 파일 저장
        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{file.name.split('.')[-1]}") as tmp_file:
            tmp_file.write(file.read())
            tmp_file_path = tmp_file.name
        
        # MinerU 명령어 구성
        cmd = [
            "mineru",
            "-p", tmp_file_path,
            "-o", output_dir,
            "-l", lang,
            "-m", method,
            "-f", str(formula).lower(),
            "-t", str(table).lower(),
            "-d", "cpu"  # Cafe24에서는 CPU만 사용
        ]
        
        # MinerU 실행
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        # 임시 파일 삭제
        os.unlink(tmp_file_path)
        
        if result.returncode == 0:
            return True, "처리 완료"
        else:
            return False, f"오류: {result.stderr}"
            
    except subprocess.TimeoutExpired:
        return False, "처리 시간이 초과되었습니다."
    except Exception as e:
        return False, f"오류 발생: {str(e)}"

def create_zip_file(output_dir, zip_path):
    """결과 파일들을 ZIP으로 압축"""
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(output_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, output_dir)
                zipf.write(file_path, arcname)

# 파일 처리
if uploaded_files:
    if st.button("🚀 파일 처리 시작", type="primary"):
        # 진행 상황 표시
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # 출력 디렉토리 생성
        output_base = tempfile.mkdtemp()
        
        processed_files = []
        failed_files = []
        
        for i, file in enumerate(uploaded_files):
            status_text.text(f"처리 중: {file.name}")
            progress_bar.progress((i + 1) / len(uploaded_files))
            
            # 각 파일별 출력 디렉토리
            file_output_dir = os.path.join(output_base, f"output_{i}")
            os.makedirs(file_output_dir, exist_ok=True)
            
            # 파일 처리
            success, message = process_file(
                file, file_output_dir, language, method, formula_parsing, table_parsing
            )
            
            if success:
                processed_files.append((file.name, file_output_dir))
            else:
                failed_files.append((file.name, message))
        
        # 결과 표시
        st.success(f"처리 완료: {len(processed_files)}개 파일")
        
        if failed_files:
            st.error(f"실패: {len(failed_files)}개 파일")
            for filename, error in failed_files:
                st.error(f"❌ {filename}: {error}")
        
        # 결과 파일 다운로드
        if processed_files:
            st.subheader("📥 결과 다운로드")
            
            # 전체 결과 ZIP 파일 생성
            zip_path = os.path.join(output_base, "mineru_results.zip")
            create_zip_file(output_base, zip_path)
            
            with open(zip_path, "rb") as f:
                st.download_button(
                    label="📦 전체 결과 다운로드 (ZIP)",
                    data=f.read(),
                    file_name="mineru_results.zip",
                    mime="application/zip"
                )
            
            # 개별 파일 다운로드
            for filename, output_dir in processed_files:
                st.subheader(f"📄 {filename} 결과")
                
                # 결과 파일들 표시
                result_files = []
                for root, dirs, files in os.walk(output_dir):
                    for file in files:
                        result_files.append(os.path.join(root, file))
                
                if result_files:
                    for result_file in result_files:
                        with open(result_file, "rb") as f:
                            file_ext = os.path.splitext(result_file)[1]
                            mime_type = "text/plain" if file_ext == ".txt" else "application/octet-stream"
                            
                            st.download_button(
                                label=f"📄 {os.path.basename(result_file)} 다운로드",
                                data=f.read(),
                                file_name=os.path.basename(result_file),
                                mime=mime_type,
                                key=f"download_{filename}_{os.path.basename(result_file)}"
                            )
                else:
                    st.warning("결과 파일을 찾을 수 없습니다.")
        
        # 임시 파일 정리
        shutil.rmtree(output_base, ignore_errors=True)

# 사용법 안내
st.markdown("---")
st.subheader("📖 사용법")
st.markdown("""
1. **파일 업로드**: PDF, PNG, JPG, JPEG 파일을 업로드하세요
2. **설정 조정**: 사이드바에서 언어와 파싱 방법을 선택하세요
3. **처리 시작**: "파일 처리 시작" 버튼을 클릭하세요
4. **결과 다운로드**: 처리 완료 후 결과 파일을 다운로드하세요

**지원 기능:**
- 📄 PDF 텍스트 추출
- 🖼️ 이미지 OCR
- 🧮 수식 인식
- 📊 테이블 인식
- 🌐 다국어 지원 (한국어, 영어, 중국어, 일본어)
""")

# 주의사항
st.markdown("---")
st.subheader("⚠️ 주의사항")
st.markdown("""
- 파일 크기는 10MB 이하로 제한됩니다
- 처리 시간은 파일 크기와 복잡도에 따라 달라집니다
- 대용량 파일의 경우 처리 시간이 오래 걸릴 수 있습니다
- CPU 기반 처리로 인해 속도가 제한될 수 있습니다
""")
