

# 🚀 AI613 Proxy - עוזר קוד מותאם אישית

השרת AI613 Proxy הוא שרת פרוקסי מקומי המיועד למפתחים שרוצים להשתמש בכוח של מודלי שפה (LLMs) בתוך סביבת הפיתוח (VSCode / Cursor / Cline), תוך שמירה על שפה עברית והתמקדות טכנית נקייה.

הכלי מבוסס על [LiteLLM](https://github.com/BerriAI/litellm) ומאפשר חיבור למגוון רחב של ספקי AI דרך ממשק אחיד.

## ✨ תכונות עיקריות

-   ✅ הוספת System Prompt מובנה לשמירה על סגנון מקצועי ותשובות בעברית
-   ✅ תמיכה ב-Streaming לתשובות בזמן אמת
-   ✅ תמיכה ב-Autocomplete (FIM)
-   ✅ ניהול מודלים גמיש דרך קובץ `config.yaml`
-   ✅ לוגים צבעוניים ומפורטים בטרמינל
-   ✅ תמיכה בכל ספקי ה-AI הנתמכים על ידי LiteLLM

## 📦 התקנה והרצה

### שיטה 1: שימוש בקובץ EXE (מומלץ למשתמשים)

1.  הורד את הקובץ `AI613_Proxy.exe` מתוך [Releases](https://github.com/AutoDidact613/LocalProxy-613/releases)
2.  צור באותה תיקייה קובץ בשם `config.yaml` (ראה דוגמה למטה)
3.  הכנס את מפתחות ה-API שלך לקובץ
4.  הפעל את `AI613_Proxy.exe`

### שיטה 2: הרצה מקוד מקור (למפתחים)

```bash
# התקנת תלויות
pip install -r requirements.txt

# הרצת השרת
python main.py
```

## ⚙️ דוגמת config.yaml

```yaml
model_list:
  - model_name: gpt-4o-mini
    litellm_params:
      model: openai/gpt-4o-mini
      api_key: sk-YOUR-KEY-HERE

  - model_name: claude-3-sonnet
    litellm_params:
      model: anthropic/claude-3-sonnet-20240229
      api_key: sk-ant-YOUR-KEY-HERE

  - model_name: gemini-pro
    litellm_params:
      model: gemini/gemini-pro
      api_key: YOUR-GOOGLE-API-KEY
```

> 💡 **טיפ:** ניתן להעתיק את `config.yaml.example` ולערוך אותו עם המפתחות שלך

## 🚀 הרצה

הפעל את הקובץ:

```bash
AI613_Proxy.exe
```

השרת ירוץ בכתובת:

```
http://127.0.0.1:5000/v1
```

תראה באנר צבעוני המאשר שהשרת פעיל ומאזין לבקשות.

## 🔌 חיבור לכלי פיתוח

### Continue (VSCode Extension)

הוסף ל-`config.json` של Continue:

```json
{
  "models": [
    {
      "title": "AI613 Chat",
      "provider": "openai",
      "model": "gpt-4o-mini",
      "apiBase": "http://localhost:5000/v1"
    }
  ],
  "tabAutocompleteModel": {
    "title": "AI613 Autocomplete",
    "provider": "openai",
    "model": "gpt-4o-mini",
    "apiBase": "http://localhost:5000/v1"
  }
}
```

### Cline (VSCode Extension)

1. פתח את הגדרות Cline
2. בחר "OpenAI Compatible" כספק
3. הגדר:
   - **Base URL:** `http://localhost:5000/v1`
   - **API Key:** כל ערך (לא נדרש כרגע)
   - **Model:** `gpt-4o-mini` (או כל מודל אחר מה-config שלך)

### Cursor

הגדר ב-Settings:
- **API Base URL:** `http://localhost:5000/v1`
- **Model:** `gpt-4o-mini`

## 🛠️ פיתוח

```bash
# התקנת תלויות
pip install -r requirements.txt

# הרצת השרת במצב פיתוח
python main.py
```

### מבנה הפרויקט

```
litellm-613/
├── main.py              # קובץ השרת הראשי
├── config.yaml          # הגדרות מודלים (לא במאגר)
├── config.yaml.example  # דוגמה להגדרות
├── requirements.txt     # תלויות Python
├── AI613_Proxy.spec     # הגדרות PyInstaller
└── README.md           # התיעוד הזה
```

## 📦 בניית EXE

לבניית קובץ הפצה עצמאי:

```bash
# התקנת PyInstaller (אם עדיין לא מותקן)
pip install pyinstaller

# בניית ה-EXE
pyinstaller AI613_Proxy.spec
```

או באופן ידני:

```bash
pyinstaller --onefile --console --name AI613_Proxy --icon=my_icon.ico main.py
```

הקובץ `AI613_Proxy.exe` ייווצר בתיקיית `dist/`.

> ⚠️ **חשוב:** כדי להפעיל את ה-EXE, יש לוודא שקיים קובץ `config.yaml` תקין באותה תיקייה. ניתן להעתיק את `config.yaml.example` כנקודת התחלה.

## 📝 רישיון

פרויקט זה זמין לשימוש חופשי לטובת הכלל.

## 🤝 תרומה

תרומות מתקבלות בברכה! אנא פתח Issue או Pull Request.

## 📧 יצירת קשר

לשאלות או בעיות, פתח [Issue](https://github.com/AutoDidact613/LocalProxy-613/issues) ב-GitHub.

---

**נור ע''י SafeAI613**
