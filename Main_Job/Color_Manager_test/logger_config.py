import logging
import os
import sys
import time
from datetime import datetime

# ───────────────────────────────
# 📦 Папка рядом с exe / скриптом
# ───────────────────────────────
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)  # .exe
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # .py

LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# ───────────────────────────────
# 🔄 Очистка файлов старше N дней
# ───────────────────────────────
def cleanup_old_logs(days=3):
    now = time.time()
    max_age = days * 24 * 60 * 60  # 3 дня в секундах

    for filename in os.listdir(LOG_DIR):
        if not filename.endswith(".log"):
            continue

        file_path = os.path.join(LOG_DIR, filename)

        try:
            file_age = now - os.path.getmtime(file_path)
            if file_age > max_age:
                os.remove(file_path)
        except Exception:
            pass


# ───────────────────────────────
# 🧠 Настройка логгера
# ───────────────────────────────
def setup_logger():
    cleanup_old_logs(days=3)

    today = datetime.now().strftime("%Y-%m-%d")
    log_file = os.path.join(LOG_DIR, f"app_{today}.log")

    logger = logging.getLogger("ColorManager")
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    handler = logging.FileHandler(log_file, encoding="utf-8")

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s"
    )
    handler.setFormatter(formatter)

    logger.addHandler(handler)
    logger.propagate = False

    return logger
