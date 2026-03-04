

# 🚀 AI613 Proxy - עוזר קוד מותאם אישית

השרת AI613 Proxy הוא שרת פרוקסי מקומי המיועד למפתחים שרוצים להשתמש בכוח של
מודלי שפה (LLMs) בתוך סביבת הפיתוח (VSCode / Cursor), תוך שמירה על שפה
עברית והתמקדות טכנית נקייה.

הכלי מבוסס על LiteLLM ומאפשר חיבור למגוון רחב של ספקי AI דרך ממשק אחיד.

## תכונות עיקריות

-   הוספת System Prompt מובנה לשמירה על סגנון מקצועי.
-   תמיכה ב‑Streaming לתשובות בזמן אמת.
-   תמיכה ב‑Autocomplete (FIM).
-   ניהול מודלים דרך קובץ config.yaml.
-   לוגים צבעוניים בטרמינל.

## התקנה והרצה

1.  הורד את הקובץ AI613_Proxy.exe מתוך Releases.
2.  צור באותה תיקייה קובץ בשם config.yaml.
3.  הכנס את המפתחות שלך לקובץ.

## דוגמת config.yaml


```yaml
model_list: 
    - model_name: gpt-4o-mini 
      litellm_params: 
        model: openai/gpt-4o-mini 
        api_key: sk-YOUR-KEY-HERE

    - model_name: claude-3-sonnet 
      litellm_params: 
        model:anthropic/claude-3-sonnet-20240229 
        api_key: sk-ant-YOUR-KEY-HERE

```

## הרצה

הפעל את הקובץ:

AI613_Proxy.exe

השרת ירוץ בכתובת:

http://127.0.0.1:5000

## חיבור ל‑VSCode באמצעות Continue

דוגמת config:

{ "title": "AI613 Chat", "provider": "openai", "model": "gpt-4o-mini",
"apiBase": "http://localhost:5000/v1" }

Autocomplete:

"tabAutocompleteModel": { "title": "AI613 Autocomplete", "provider":
"openai", "model": "gpt-4o-mini", "apiBase": "http://localhost:5000/v1"
}

## פיתוח

pip install flask litellm PyYAML

python proxy_server.py

## בניית EXE

pyinstaller --onefile --console --name AI613_Proxy --icon=app_icon.ico
--collect-all litellm proxy_server.py

## רישיון

שימוש חופשי לטובת הכלל.
