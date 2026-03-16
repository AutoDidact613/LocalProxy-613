

from litellm import Router
from flask import Flask, request, Response, stream_with_context, jsonify
import yaml
import json
import os
import sys
import io


# 1. הגדרת הטרמינל לתמיכה בעברית ובצבעים
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    os.system('') # תמיכה בקודי צבע ANSI

app = Flask(__name__)

# --- הגדרות קבועות ---
CHAT_SYSTEM_PROMPT = {
    "role": "system",
    "content": """
You are an AI coding assistant inside Cursor/VSCode.
Important rules:
1. Never provide real-world examples, references, or stories.
2. Focus only on technical aspects and maintain a professional tone.
3. Provide all explanations strictly in Hebrew.
"""}

AUTOCOMPLETE_SYSTEM_PROMPT = "Return ONLY code. No explanations. Professional clean code."
GITHUB_URL = "https://github.com/AutoDidact613/LocalProxy-613"

def print_banner():
    banner = f"""\033[93m
    #################################################
    #                                               #
    #      █████╗ ██╗ ██████╗  ██╗██████╗           #
    #     ██╔══██╗██║██╔════╝ ███║╚════██╗          #
    #     ███████║██║███████╗ ╚██║ █████╔╝          #
    #     ██╔══██║██║██╔═══██╗ ██║ ╚═══██╗          #
    #     ██║  ██║██║╚██████╔╝ ██║██████╔╝          #
    #     ╚═╝  ╚═╝╚═╝ ╚═════╝  ╚═╝╚═════╝           #
    #                                               #
    #   GitHub: {GITHUB_URL}   #
    #                                               #
    #################################################\033[0m"""
    print(banner, flush=True)


def get_config_path() -> str:
    """Find (or suggest) the config.yaml path.

    Priority:
      1) Current working directory (so users can edit it next to the exe).
      2) Directory of the running executable (when bundled).
      3) Directory of this script (when running from source).

    If no config exists, we return the first writable location where it should live.
    """
    cwd = os.getcwd()
    exe_dir = os.path.dirname(sys.executable) or cwd
    script_dir = os.path.dirname(os.path.abspath(__file__))

    candidates = [
        os.path.join(cwd, 'config.yaml'),
        os.path.join(exe_dir, 'config.yaml'),
        os.path.join(script_dir, 'config.yaml'),
    ]

    for p in candidates:
        if os.path.exists(p):
            return p

    # If none exist, return the most likely location where the user should place/configure it.
    return os.path.join(exe_dir, 'config.yaml')

# def create_router():
#     path = get_config_path()
#     try:
#         if not os.path.exists(path):
#             return None
#         with open(path, 'r', encoding='utf-8') as f:
#             config_data = yaml.safe_load(f)
#         return Router(model_list=config_data['model_list'])
#     except Exception as e:
#         print(f"\033[91m[ERROR] Router creation failed: {e}\033[0m")
#         return None


def create_router():
    path = get_config_path()
    print(f"\033[94m[CONFIG]\033[0m Using config: {path}")

    try:
        if not os.path.exists(path):
            print(f"\033[91m[ERROR] Config file not found at: {path}\033[0m")
            print("Place a valid config.yaml next to the executable and rerun.")
            return None

        with open(path, 'r', encoding='utf-8') as f:
            config_data = yaml.safe_load(f)

        # הדפסה לבדיקה שהנתונים אכן קיימים
        if 'model_list' in config_data:
            print(f"\033[94m[DEBUG]\033[0m Found {len(config_data['model_list'])} models in config.")

        # יצירת הראוטר בצורה מפורשת
        # from litellm import Router
        new_router = Router(model_list=config_data['model_list'])

        if new_router is None:
            print("\033[91m[ERROR] LiteLLM returned None for Router\033[0m")

        return new_router
    except Exception as e:
        print(f"\033[91m[ERROR] Router creation failed: {e}\033[0m")
        return None

router = create_router()



@app.route('/hello', methods=['POST'])
def health():
    return jsonify({"success": True})

@app.route('/v1/chat/completions', methods=['POST'])
def chat_proxy():
    if not router:
        return jsonify({"error": "Router not initialized. Check config.yaml"}), 500
    data = request.json
    model = data.get("model", "unknown")
    print(f"\033[92m[CONNECTED]\033[0m Chat: \033[96m{model}\033[0m")
    
    messages = data.get("messages", [])
    messages.insert(0, CHAT_SYSTEM_PROMPT)
    
    try:
        response = router.completion(model=model, messages=messages, stream=data.get("stream", False))
        if data.get("stream"):
            def generate():
                for chunk in response:
                    yield f"data: {json.dumps(chunk.to_dict())}\n\n"
                yield "data: [DONE]\n\n"
            return Response(stream_with_context(generate()), mimetype='text/event-stream')
        return Response(json.dumps(response.to_dict()), mimetype='application/json')
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/v1/completions', methods=['POST'])
def autocomplete_proxy():
    if not router: return jsonify({"error": "Router error"}), 500
    data = request.json
    model = data.get("model", "unknown")
    print(f"\033[94m[AUTOCOMPLETE]\033[0m From: \033[96m{model}\033[0m")
    prompt = f"{AUTOCOMPLETE_SYSTEM_PROMPT}\n\n{data.get('prompt', '')}"
    try:
        response = router.text_completion(model=model, prompt=prompt)
        return Response(json.dumps(response.to_dict()), mimetype='application/json')
    except Exception as e:
        return jsonify({"error": str(e)}), 500



# --- הבלוק הראשי (פעם אחת בלבד!) ---
if __name__ == '__main__':

    # # 1. השתקת Flask
    # import flask.cli
    # flask.cli.show_server_banner = lambda *args: None
    # logging.getLogger('werkzeug').setLevel(logging.ERROR)

    # # 2. ניקוי מסך (חשוב לעשות לפני הכל)
    # if os.name == 'nt': os.system('cls')
    # os.system('') 

    # 3. אתחול הראוטר (חייב לקרות לפני app.run!)
    # ודאי שהשורה הזו קוראת לפונקציה ומכניסה את התוצאה למשתנה router
    # router = create_router()

    # 4. הדפסת הבאנר
    print_banner()

    # 5. בדיקה שהראוטר הצליח לעלות
    if router:
        print(f"\033[92m[SUCCESS]\033[0m AI613 Proxy is active and listening...")
        print(f"\033[94m[CONFIG]\033[0m Base URL: http://localhost:5000/v1")
        print("-" * 50, flush=True)
        
        # 6. הרצת השרת - השורה הזו חייבת להיות אחרונה בבלוק!
        app.run(port=5000, debug=False, threaded=True, host='127.0.0.1', use_reloader=False)
    else:
        print(f"\033[91m[CRITICAL] הראוטר לא אותחל. בדקי את config.yaml\033[0m")
        input("לחצי על Enter ליציאה...")
