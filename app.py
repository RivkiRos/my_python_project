from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from groq import Groq
import os
import traceback

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
app = Flask(__name__)


@app.route('/')
def index():
    """דף הבית שמוביל לצ'אטבוט"""
    return render_template('index.html')

SYSTEM_PROMPT = """
אתה צ'אטבוט לימודי.
מותר לך לענות אך ורק על מושגים בסיסיים בשוק ההון למתחילים.

כללים:
- הסבר בשפה פשוטה
- אל תיתן ייעוץ השקעות
- אם השאלה אינה קשורה לשוק ההון – סרב בנימוס
-אל תענה על אמירות או על שאלות אישות, כל קלט שנשלח אליך והוא אינו  שייך למושגים בסיסים בשוק ההון עליך לסרב בנימוס.
"""
conversation = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

# ======================
# לוגיקת צ'אט
# ======================

def get_bot_answer(user_input: str) -> str:
    """דף הצ'אטבוט"""
    try:
        print(f"📝 קיבלתי שאלה: {user_input}")
        
        conversation.append({
            "role": "user",
            "content": user_input
        })

        print("🔄 שליחה ל-Groq API...")
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=conversation
        )

        answer = response.choices[0].message.content
        print(f"✅ קיבלתי תשובה: {answer[:100]}...")
        
        # הוספת תשובת הבוט לזיכרון
        conversation.append({
            "role": "assistant",
            "content": answer
        })
        conversation[:] = conversation[-12:]

        return answer
    
    except Exception as e:
        error_msg = f"❌ שגיאה ב-get_bot_answer: {str(e)}\n{traceback.format_exc()}"
        print(error_msg)
        raise



@app.route('/chat')
def chat():
    """דף הצ'אטבוט"""
    return render_template('chat.html')


@app.route("/api/chat", methods=["POST"])
def chat_api():
    data = request.get_json()
    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "status": "error",
            "message": "אנא הזינו שאלה"
        }), 400

    answer = get_bot_answer(question)

    return jsonify({
        "status": "success",
        "question": question,
        "answer": answer
    })




if __name__ == '__main__':
    app.run(debug=True, port=5000)
