import json

def process_api_response(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as f:
        content = f.read()
    
    try:
        data = json.loads(content)
        return data
    except json.JSONDecodeError:
        if "<html" in content.lower():
            print("❌ ОШИБКА API: Сервер вернул HTML (Bad Gateway 502) вместо JSON.")
        else:
            print("❌ ОШИБКА: Неизвестный формат.")
        return None

if __name__ == "__main__":
    process_api_response("data/final/api_response_error.html")  
