from itertools import count

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field


class TaskInput(BaseModel):
    title: str = Field(min_length=1, max_length=120, pattern=r"\S")


class Task(TaskInput):
    id: int


def create_app() -> FastAPI:
    app = FastAPI(title="Список задач")
    tasks: dict[int, Task] = {}
    ids = count(1)

    @app.get("/")
    async def health():
        return {"status": "ok"}

    @app.get("/tasks")
    async def list_tasks() -> list[Task]:
        return list(tasks.values())

    @app.post("/tasks", status_code=201)
    async def add_task(data: TaskInput) -> Task:
        task = Task(id=next(ids), title=data.title.strip())
        tasks[task.id] = task
        return task

    @app.delete("/tasks/{task_id}", status_code=204)
    async def remove_task(task_id: int):
        if tasks.pop(task_id, None) is None:
            raise HTTPException(404, "Задача не найдена")
        return Response(status_code=204)

    return app


app = create_app()
