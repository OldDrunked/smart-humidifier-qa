from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
import re
app = FastAPI(title="Api_Guardian")
@app.get("/api/v1/humidifier")
async def humidifier_data():
    return{"status":"ok", "humidity":40,"temperature":22}
# эндпоинт с багом для ИИ-тестировщика
@app.get("/api/v1/device/{device_id}")
async def get_device_data(device_id:int):
    if device_id<0:
        return 1/0
    return {"status":"online", "device_id":device_id}
@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_data():
    html_content = """
    <!DOCTYPE html>
    <html>
        <head>
            <title>PingOcean Dashboard</title>
        </head>
        <body>
            <h1>PingOcean Control Panel</h1>
            <input id="user-input" type="text" placeholder="Введите параметр..." />
            <button id="check-btn" onclick="sendRequest()">Проверить</button>
            <div id="status-box"></div>
            <script>
                async function sendRequest() {
                    const val = document.getElementById('user-input').value;
                    const response = await fetch(`/api/v1/humidifier?q=${encodeURIComponent(val)}`);
                    document.getElementById('status-box').innerText = "Status: " + response.status;
                }
            </script>
        </body>
    </html>
    """
    return HTMLResponse(status_code=200, content=html_content)



# компиляция паттернов для поиска sql-иньекций и xss-уязвимостей
sqli_patern=re.compile(r"('|--|select|union|insert|update|delete|drop|\bor\b\s+\d+=\d+|<script.*?|javascript:|on\w+\s*=)", re.IGNORECASE)
async def ai_analyze(log_data:str)->dict:
    print(f"Анализ логов через ИИ")
    if "hack" in log_data or "attack" in log_data:
        return {"is_attack":True,"attack_type":"attack","confidence":0.89}
    return {"is_attack":False,"attack_type":"none","confidence":0.0}
@app.middleware("http")
async def middleware(request: Request, call_next):
    print(f"Часовой зафиксировал запрос к {request.url.path}")
    full_req=f"{request.url.path}?{request.query_params}"
    #сначала первый рубеж защиты
    if sqli_patern.search(full_req):
       print(f"Сигнатура атак заблокирована!")
    # мгновенный разворот хакера с кодом 403 Forbidden
       return JSONResponse(status_code=403, content={"detail": "Access Denied: SQLi/XSS signature detected"})
    if "test" in full_req.lower() or "hack" in full_req.lower():
        ai_answer=await ai_analyze(full_req)
        if ai_answer.get("is_attack"):
            print(f" РУБЕЖ 2 (AI): Оракул обнаружил атаку! Тип: {ai_answer['attack_type']}")
            return JSONResponse(
                status_code=403,
                content={"detail": "Access Denied: AI guardian blocked hack"}
            )

    response = await call_next(request)
    return response

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
