# צ'אטבוט שוק הון 📈🤖

צ'אטבוט אינטראקטיבי ללימוד שוק הון למתחילים, מופעל על ידי AI של Groq.

## תכונות ✨

- 💬 ממשק צ'אט אינטראקטיבי בעברית
- 🎨 עיצוב מודרני וניתן להגיב
- 🤖 AI חכם ממודל Groq (llama-3.3)
- 📚 עדכון הודעות עם זיכרון הקשר
- 🛡️ בדיקות בטיחות לשאלות רלוונטיות

## דרישות 📋

- Python 3.8+
- Groq API Key (חינמי ב-https://console.groq.com)

## התקנה 🚀

### 1. Clone את הrepo
```bash
git clone https://github.com/YOUR_USERNAME/my_python_project.git
cd my_python_project
```

### 2. יצור virtual environment
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. התקן dependencies
```bash
pip install -r requirements.txt
```

### 4. צור קובץ .env
```bash
# העתק את .env.example
cp .env.example .env
```

### 5. הוסף את ה-API Key שלך
ערוך את `.env` והוסף את ה-Groq API Key שלך:
```
GROQ_API_KEY=your_api_key_here
```

## שימוש 🎯

```bash
python app.py
```

אם כל דבר עובד, תראה:
```
 * Running on http://127.0.0.1:5000
```

כנס ל-http://localhost:5000 בדפדפן שלך!

## מבנה הפרויקט 📁

```
my_python_project/
├── app.py                 # ה-Flask server הראשי
├── templates/
│   ├── index.html        # דף הבית
│   └── chat.html         # דף הצ'אט
├── static/
│   └── style.css         # עיצוב
├── test_groq.py          # בדיקת Groq API
├── list_models.py        # רשימת מודלים זמינים
├── requirements.txt      # dependencies
├── .env.example          # תבנית .env
├── .gitignore            # קבצים לא להעלות
└── README.md            # קובץ זה
```

## API Endpoints 🔌

### GET `/`
מחזיר את דף הבית

### GET `/chat`
מחזיר את דף הצ'אטבוט

### POST `/api/chat`
שולח שאלה וקיבול תשובה

**Request:**
```json
{
  "question": "מה זה מניה?"
}
```

**Response:**
```json
{
  "status": "success",
  "question": "מה זה מניה?",
  "answer": "מניה היא..."
}
```

## טכנולוגיות 🛠️

- **Backend**: Flask (Python)
- **AI**: Groq API + Llama 3.3
- **Frontend**: HTML5 + CSS3 + Vanilla JS
- **Environment**: python-dotenv

## שגיאות נפוצות 🐛

### "GROQ_API_KEY not found"
- בדוק שיש לך קובץ `.env` בתיקייה הראשית
- ודא שה-API Key שלך נכון

### "Model decommissioned"
- בדוק אילו מודלים זמינים: `python list_models.py`
- עדכן את שם המודל ב-`app.py`

## שיפורים עתידיים 💡

- [ ] הוספת database לשמירת היסטוריה
- [ ] תמונות מחוויקות
- [ ] תוצאות עם sources
- [ ] Multi-language support

## מחבר 👩‍💻

[הוסף את השם שלך כאן]

## לייסנס 📄

This project is open source - feel free to use it!

---

**אם יש שאלות, פתח Issue ב-GitHub!** 🙋‍♀️
