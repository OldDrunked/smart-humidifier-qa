import subprocess

import os

model_name = "Llama-3.2-3B-Instruct-Q4_0.gguf"
model_path = "D:/ai_models"
def run_pytest(test_file:str)->tuple[int,str]:
    res=subprocess.run(["pytest", test_file, "--tb=short"],
    capture_output = True, #не печатаем вывод в консоль а сохраняем в память
    text=True, encoding="utf-8", errors="replace", #чтоб вывод в виде обычной строчки приходил  а не набора байтов, и не упал на кириллице из твоих print("Часовой зафиксировал...")
    )
    return res.returncode, res.stdout+"\n"+res.stderr

def analyze_failure(pytest_log: str)->str:
    if not os.path.exists(model_path):
        print(
            "Локальная модель не найдена (среда CI/CD). Формируем базовый отчет из лога..."
        )
        return f"# Автоматический отчет об ошибке (CI/CD)\n\n```text\n{pytest_log}\n```"
    from gpt4all import GPT4All
    print("Обнаружены упавшие тесты! Подключаем ИИ-аналитика для разбора...")
    model=GPT4All(model_name=model_name, model_path=model_path)
    prompt = f"""Ты — Senior QA Engineer. Проанализируй лог падения автотестов pytest и составь краткий, четкий баг-репорт на русском языке в формате Markdown.

    Лог выполнения pytest:
    ```text
    {pytest_log}
    ```
    Структура отчета:
    1. Заголовок бага
    2. Критичность (Severity)
    3. Шаги воспроизведения
    4. Фактический результат (с указанием точной ошибки из лога)
    5. Ожидаемый результат
    6. Вероятная причина (Root Cause) и рекомендация по исправлению
    """
    with model.chat_session():
        report=model.generate(prompt, max_tokens=1500, temp=0.2)
        return report
def save_bugs_report(bug_report:str):
    with open("bug_report.md","w",encoding="utf-8") as f:
        f.write(bug_report)
    pass
if __name__ == "__main__":
    code,log=run_pytest("test_ai_generated.py")
    if code==0:
        print("Все прошло успешно")
        pass
    else:
        bug=analyze_failure(log)
        save_bugs_report(bug)
        print("Готово! ИИ-аналитик сформировал отчет в файле bug_report.md")



