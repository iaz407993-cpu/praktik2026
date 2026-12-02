"""Запуск дашборду: python start.py  ->  відкриває http://127.0.0.1:8000/ у браузері."""
import os
import sys
import threading
import webbrowser

HOST, PORT = "127.0.0.1", int(os.getenv("PORT", "8000"))

try:
    import fastapi  # noqa: F401
    import uvicorn
except ImportError:
    sys.exit("Не встановлено залежності. Виконайте:  python -m pip install -r requirements.txt")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    url = f"http://{HOST}:{PORT}/"
    print(f"Дашборд: {url}\nБрендбук: {url}brandbook\nДокументація API: {url}docs\nЗупинити: Ctrl+C")
    threading.Timer(2.0, lambda: webbrowser.open(url)).start()
    uvicorn.run("app.main:app", host=HOST, port=PORT, reload=False)
