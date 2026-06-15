from flask import Flask, render_template, request, jsonify, session
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = "student_assistant_secret_key_2026"

# =========================
# إعدادات OpenRouter
# =========================
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
#OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "~openai/gpt-latest")


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# =========================
# الصفحات
# =========================
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/subjects")
def subjects():
    return render_template("subjects.html")

@app.route("/chat")
def chat():
    if "chat_history" not in session:
        session["chat_history"] = []
    return render_template("chat.html", chat_history=session["chat_history"])

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

# =========================
# API للمساعد الذكي
# =========================
@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "الرجاء كتابة سؤال"}), 400

    if not OPENROUTER_API_KEY:
        return jsonify({"error": "لم يتم العثور على مفتاح OpenRouter داخل ملف .env"}), 500

    if "chat_history" not in session:
        session["chat_history"] = []

    messages = [
        {
            "role": "system",
            "content": (
                "أنت مساعد ذكي تعليمي للطلاب. "
                "أجب باللغة العربية بشكل واضح ومبسط ومنظم. "
                "اشرح المفاهيم خطوة بخطوة عند الحاجة."
            )
        }
    ]

    # إضافة الذاكرة المؤقتة السابقة
    for item in session["chat_history"]:
        messages.append({"role": "user", "content": item["user"]})
        messages.append({"role": "assistant", "content": item["bot"]})

    # إضافة السؤال الحالي
    messages.append({"role": "user", "content": question})

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:5000",
        "X-Title": "Student Smart Assistant"
    }

    payload = {
        "model": OPENROUTER_MODEL,
        "messages": messages
    }

    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=60)
        result = response.json()

        if response.status_code == 200 and "choices" in result:
            answer = result["choices"][0]["message"]["content"]

            # حفظ المحادثة مؤقتًا
            history = session["chat_history"]
            history.append({
                "user": question,
                "bot": answer
            })
            session["chat_history"] = history
            session.modified = True

            return jsonify({"answer": answer})
        else:
            error_message = result.get("error", {}).get("message", "فشل الاتصال بـ OpenRouter")
            return jsonify({"error": error_message, "details": result}), 500

    except Exception as e:
        return jsonify({"error": f"حدث خطأ: {str(e)}"}), 500



# =========================
# مسح المحادثة
# =========================
@app.route("/clear-chat", methods=["POST"])
def clear_chat():
    session["chat_history"] = []
    session.modified = True
    return jsonify({"message": "تم مسح المحادثة"})

# =========================
# تشغيل المشروع
# =========================
if __name__ == "__main__":
    app.run(debug=False)
