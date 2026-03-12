from fastapi import FastAPI
from routes.tasks import router as tasks_router
from database import crear_tabla

app = FastAPI()

crear_tabla()

@app.get("/")
def inicio():
    return {"mensaje": "Task Manager API funcionando"}

app.include_router(tasks_router)