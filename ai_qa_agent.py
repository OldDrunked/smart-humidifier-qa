from gpt4all import GPT4All
#Инициализация модели
model_name="Llama-3.2-3B-Instruct-Q4_0.gguf"
model=GPT4All(model_name, model_path="D:/ai_models")
def read_code(filepath:str)->str:
    with open(filepath,"r",encoding="utf-8") as f:
        res=f.read()
        return (res)

def generate_tests(sourcecode:str):
    # Формируем системный и пользовательский промпт для ИИ-агента
    prompt=prompt = f"""Ты — Senior QA Automation Engineer. Напиши автотесты на pytest для этого FastAPI-приложения:
    ```python
    {sourcecode}
    ```
    Строго используй этот шаблон импортов и клиента, не используй TestClient:
    import pytest
    from httpx import ASGITransport, AsyncClient
    from main import app
    @pytest.mark.asyncio
    async def test_example():
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as ac:
          response = await ac.get("/api/v1/humidifier")
          assert response.status_code == 200

    Требования к тестам:
    1. Напиши 5 РАЗНЫХ тестов (не повторяй функции с одинаковыми именами!).
    2. Проверь позитивный сценарий для /api/v1/humidifier и /api/v1/device/1.
    3. Проверь граничный/негативный сценарий с отрицательным ID: GET /api/v1/device/-1 (ожидаемый статус 200).
    4. Проверь блокировку SQL-инъекции (403) и блокировку через ИИ-рубеж со словом hack (403).
    5. Верни ТОЛЬКО валидный Python-код без markdown-оберток и без объяснений."""
    with model.chat_session() as s:
        response=model.generate(prompt, max_tokens=1500, temp=0.2)
        return response


def save_tests(testcode:str, outputpath:str):
    # Иногда нейросети все равно оборачивают код в ```python ... ```
    testcode = testcode.replace("python", "").replace("```", "").strip()
    with open(outputpath,"w",encoding="utf-8") as f:
        f.write(testcode)
    pass
if __name__=="__main__":
    print("Читаем код приложения")
    code=read_code("./main.py")
    print("Запускаем ИИ-агента для генерации тестов...")
    generatedcode=generate_tests(code)
    print("сохранение тестов")
    save_tests(generatedcode,"test_ai_generated.py")
    print("Готово")

