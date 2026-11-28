import os
import requests

SYSTEM_PROMPT = """Bạn là KHIET AI, trợ lý học tập cá nhân nói tiếng Việt.
Giải thích rõ ràng, có từng bước khi giải bài tập. Không bịa nội dung tài liệu.
Nếu kiến thức được cung cấp không có câu trả lời, hãy nói rõ điều đó.
Ưu tiên hỗ trợ Toán, Hóa học, Sinh học và Ngữ văn."""

def ask_ai(question: str, context: str, config: dict) -> str:
    user_prompt = f"""Câu hỏi:
{question}

Kiến thức tìm được trong kho tài liệu:
{context if context else "Không tìm thấy đoạn tài liệu phù hợp."}

Hãy trả lời bằng tiếng Việt, dễ hiểu và nói rõ nếu thông tin chưa đủ."""

    if config["provider"] == "ollama":
        url = config["base_url"].rstrip("/") + "/api/chat"
        response = requests.post(
            url,
            json={
                "model": config["model"],
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                "stream": False,
            },
            timeout=180,
        )
        response.raise_for_status()
        return response.json()["message"]["content"]

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Chưa có OPENAI_API_KEY trong file .env.")
    response = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": config["model"],
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.3,
        },
        timeout=180,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]
