# Smart Humidifier — Full-Cycle QA & AI Automation Pipeline

![QA & AI Pipeline](https://github.com)

Пет-проект, демонстрирующий полный цикл автоматизации тестирования веб-сервиса (API + UI), контейнеризацию и интеграцию локальных LLM-агентов в CI/CD конвейер.

## Стек технологий
* **Backend & Security:** Python 3.11, FastAPI, Uvicorn, кастомный WAF Middleware (фильтрация SQLi + детектор аномалий).
* **Test Automation:** `pytest`, `httpx` (асинхронное API-тестирование), `Playwright` (E2E UI-тестирование в Chromium).
* **AI QA Agents:** локальная LLM (`Llama-3.2-3B-Instruct` через `GPT4All`) для генерации краевых тест-кейсов и Root Cause анализа логов падения.
* **DevOps & CI/CD:** Docker (`Dockerfile`), GitHub Actions (`.github/workflows/ci.yml`), GitLab CI (`.gitlab-ci.yml`).

## Архитектура проекта
* `main.py` — веб-сервис управления умным увлажнителем воздуха с многоуровневым WAF Middleware и логированием запросов.
* `test_api.py` — базовые автотесты REST API (проверка валидных запросов и блокировки инъекций `403 Forbidden`).
* `test_ui.py` — E2E UI-тесты дашборда на Playwright (проверка рендеринга, работы кнопок и реакции интерфейса на блокировку WAF).
* `ai_qa_agent.py` — ИИ-агент, анализирующий исходный код `main.py` и генерирующий негативные/граничные автотесты (`test_ai_generated.py`).
* `ai_bug_reporter.py` — оркестратор прогона тестов, перехватывающий стектрейсы `pytest` и формирующий структурированный баг-репорт (`bug_report.md`).

## Как работает CI/CD конвейер
При каждом `push` в репозиторий автоматически запускаются два этапа:
1. **`regression_test`** — разворачивает окружение Ubuntu + Chromium, поднимает FastAPI-сервер и прогоняет детерминированный регресс (`test_api.py`, `test_ui.py`).
2. **`ai_qa_check`** — запускает прогон сгенерированных тестов (`test_ai_generated.py`), фиксирует краевые дефекты (например, необработанный `ZeroDivisionError` при `device_id <= 0`) и сохраняет отчет в **Artifacts** сборки.
