# window_manager.py
from .logger_config import setup_logger

logger = setup_logger()
    



open_windows = []  # Глобальный список для хранения открытых окон
logger.info("open_windows: %s", open_windows)
def add_window(window):
    """Добавляет новое окно в список открытых окон."""
    open_windows.append(window)
    # Устанавливаем обработчик закрытия окна
    window.protocol("WM_DELETE_WINDOW", lambda: close_all_windows_except(window))
    logger.info("open_windows2: %s", open_windows)
def close_all_windows_except(except_window):
    """Закрывает все окна, кроме указанного."""
    # Создаем список для удаления окон после итерации
    windows_to_close = [window for window in open_windows if window != except_window]
    
    for window in windows_to_close:
        logger.info("delete_window: %s", window)  # Выводим информацию о закрытом окне
        window.destroy()
        open_windows.remove(window)  # Удаляем закрытое окно из списка

    logger.info("open_windows after closing: %s", open_windows)