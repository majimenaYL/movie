import google.generativeai as genai
import os

GOOGLE_API_KEY = "AIzaSyCjzvzC-rRyWTdoA6YiHCXFpd2hBT9Bvcw"

genai.configure(api_key=GOOGLE_API_KEY)

# 自动匹配您权限内最顶尖的模型
def get_model():
    # 根据您的测试结果，您拥有 3.0 和 2.5 系列的超前权限
    candidate_models = [
        'gemini-3-flash-preview', 
        'gemini-2.5-flash', 
        'gemini-2.0-flash',
        'gemini-flash-latest'
    ]
    
    for model_name in candidate_models:
        try:
            m = genai.GenerativeModel(model_name)
            # 快速验证模型是否真正可用
            m.generate_content("ping", generation_config={"max_output_tokens": 1})
            print(f"--- Gemini: Successfully using bleeding-edge model: {model_name} ---")
            return m
        except Exception as e:
            print(f"--- Gemini: Model {model_name} not available, trying next... ---")
            continue
            
    raise Exception("No accessible Gemini models found in your premium whitelist.")

try:
    model = get_model()
except Exception as e:
    print(f"CRITICAL ERROR: {e}")
    model = None

# 安全设置
safety_settings = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
]

def get_chatbot_response(user_message, history=[]):
    if not model:
        return "AI system is offline. Please check your API key and permissions."
        
    chat_history = []
    for h in history:
        role = 'user' if h['role'] == 'user' else 'model'
        chat_history.append({'role': role, 'parts': [h['content']]})
    
    try:
        chat = model.start_chat(history=chat_history)
        
        # 增加极其严格的纯文本指令
        instruction = (
            "You are a world-class movie expert. Provide deep insights and analysis. "
            "CRITICAL: Always respond in PLAIN TEXT ONLY. "
            "Do NOT use any Markdown formatting. "
            "Do NOT use bold (no ** symbols), do NOT use italics, and do NOT use bullet points or hashtags. "
            "Use only plain paragraphs and standard punctuation. "
        )
        
        response = chat.send_message(instruction + user_message, safety_settings=safety_settings)
        return response.text
    except Exception as e:
        print(f"Chatbot Error: {e}")
        return f"System Error: {str(e)}"

def analyze_sentiment_gemini(text):
    if not model:
        return [{"label": "neutral", "prob": 0.5}]
    prompt = f"Analyze sentiment (positive/negative) and return strict JSON format: {text}"
    try:
        response = model.generate_content(prompt, safety_settings=safety_settings)
        res_text = response.text.replace('```json', '').replace('```', '').strip()
        import json
        return [json.loads(res_text)]
    except:
        return [{"label": "neutral", "prob": 0.5}]
