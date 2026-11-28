from pathlib import Path
import os

import streamlit as st
from dotenv import load_dotenv

from brain.chat import ask_ai
from brain.knowledge import add_document, search_knowledge
from brain.memory import get_history, init_db, save_message

load_dotenv()
BASE_DIR = Path(__file__).parent
DOC_DIR = BASE_DIR / "data" / "documents"
DOC_DIR.mkdir(parents=True, exist_ok=True)
init_db()

st.set_page_config(page_title="KHIET AI", page_icon="🧠", layout="wide")
st.title("🧠 KHIET AI")
st.caption("Trợ lý học tập cá nhân • Python • Hybrid AI")

with st.sidebar:
    st.header("⚙️ Cấu hình AI")
    provider = st.radio("Chọn cách chạy", ["Ollama (cục bộ)", "API (đám mây)"])
    if provider == "Ollama (cục bộ)":
        model = st.text_input("Tên model Ollama", value=os.getenv("OLLAMA_MODEL", "llama3.2"))
        base_url = st.text_input("Địa chỉ Ollama", value=os.getenv("OLLAMA_URL", "http://localhost:11434"))
        config = {"provider": "ollama", "model": model, "base_url": base_url}
    else:
        model = st.text_input("Tên model API", value=os.getenv("API_MODEL", "gpt-4o-mini"))
        config = {"provider": "api", "model": model}

    st.divider()
    st.subheader("📚 Nạp kiến thức")
    uploads = st.file_uploader(
        "Chọn PDF, DOCX hoặc TXT",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True,
    )
    if st.button("Nạp tài liệu", use_container_width=True):
        if not uploads:
            st.warning("Bạn hãy chọn ít nhất một tài liệu.")
        else:
            for upload in uploads:
                target = DOC_DIR / Path(upload.name).name
                target.write_bytes(upload.getvalue())
                try:
                    count = add_document(target)
                    st.success(f"Đã nạp {upload.name} ({count} đoạn).")
                except Exception as exc:
                    st.error(f"Không thể nạp {upload.name}: {exc}")

    st.caption("Tài liệu được lưu trên máy chạy ứng dụng, không tải lên GitHub.")

st.subheader("💬 Trò chuyện")
for item in get_history(limit=30):
    with st.chat_message(item["role"]):
        st.markdown(item["content"])

question = st.chat_input("Hỏi KHIET AI về bài học hoặc tài liệu của bạn...")
if question:
    st.chat_message("user").markdown(question)
    save_message("user", question)
    with st.chat_message("assistant"):
        with st.spinner("KHIET AI đang suy nghĩ..."):
            try:
                context = search_knowledge(question, n_results=4)
                answer = ask_ai(question, context, config)
                st.markdown(answer)
                save_message("assistant", answer)
            except Exception as exc:
                st.error(f"Có lỗi: {exc}")
