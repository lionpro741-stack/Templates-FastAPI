from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import uvicorn
import os

# Создаем приложение
app = FastAPI()

# Проверяем существование папки templates
templates_dir = "templates"
if not os.path.exists(templates_dir):
    os.makedirs(templates_dir)
    print(f"✅ Создана папка {templates_dir}")
else:
    print(f"✅ Папка {templates_dir} уже существует")

# Настраиваем шаблоны
templates = Jinja2Templates(directory=templates_dir)

# Простые переменные
name = "Анна"
age = 30
city = "Санкт-Петербург"
counter = 0


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    global counter
    counter += 1

    # Самые простые переменные для передачи
    context = {
        "request": request,
        "name": name,
        "age": age,
        "city": city,
        "counter": counter,
        "message": "Привет из FastAPI!"
    }

    return templates.TemplateResponse("index.html", context)


@app.get("/health")
async def health_check():
    return {"status": "ok", "counter": counter}



if __name__ == "__main__":
    print("🚀 Запуск сервера...")
    print("🌐 Откройте http://127.0.0.1:8000 в браузере")
    uvicorn.run(app, host="127.0.0.1", port=8000)
