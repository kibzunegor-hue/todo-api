# Список задач на FastAPI

Учебный сервер для одного процесса. При перезапуске список очищается.

## Запуск в Windows PowerShell

Из папки проекта с установленным Python 3.12 выполните

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app
```

Откройте [Swagger UI](http://127.0.0.1:8000/docs). Для каждой операции нажмите Try it out, затем Execute.

1. GET / возвращает статус ok.
2. POST /tasks с телом `{"title":"Сдать работу"}` создаёт задачу и возвращает её id.
3. GET /tasks показывает весь список.
4. DELETE /tasks/{task_id} удаляет задачу по полученному id. Повторное удаление возвращает 404.

Остановите сервер сочетанием Ctrl+C.

## Локальная проверка

```powershell
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m pytest -q
```

Файл .github/workflows/ci.yml задаёт те же проверки для push, pull_request и ручного запуска на GitHub Actions. Результаты доступны в Actions → API checks → test.
