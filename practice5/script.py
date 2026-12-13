import os

print("Запуск скрипта автоматизации...")
if os.path.exists("main.py"):
    print("Успех: файл main.py найден!")
    print("Проверка завершена.")
else:
    print("Ошибка: файл main.py не найден.")
    