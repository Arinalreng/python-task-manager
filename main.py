from dataclasses import dataclass

@dataclass
class Task:
    id: int
    name: str
    status: str = "Не выполнена"

# --- ЛОГИКА ДЛЯ ТЕСТОВ (без input) ---
def add_task_logic(tasks: list, name: str) -> None:
    if not name.strip():
        raise ValueError("Название не может быть пустым")
    task_id = max((t.id for t in tasks), default=0) + 1
    tasks.append(Task(id=task_id, name=name.strip()))

def delete_task_logic(tasks: list, task_id: int) -> None:
    for i, t in enumerate(tasks):
        if t.id == task_id:
            del tasks[i]
            return
    raise ValueError("Задача не найдена")

def mark_done_logic(tasks: list, task_id: int) -> None:
    for t in tasks:
        if t.id == task_id:
            t.status = "Выполнена"
            return
    raise ValueError("Задача не найдена")

# --- ФУНКЦИИ ДЛЯ РАБОТЫ В КОНСОЛИ ---
def show_menu() -> None:
    print("\n=== МЕНЕДЖЕР ЗАДАЧ ---")
    print("1. Добавить задачу")
    print("2. Просмотреть задачи")
    print("3. Отметить выполненной")
    print("4. Удалить задачу")
    print("5. Помощь")
    print("6. Выход")

def add_task(tasks: list[Task]) -> None:
    name = input("Введите название задачи: ")
    try:
        add_task_logic(tasks, name)
        print(f"Задача '{name.strip()}' добавлена.")
    except ValueError as e:
        print(f"Ошибка: {e}")

def view_tasks(tasks: list[Task]) -> None:
    if not tasks:
        print("Список задач пуст.")
        return
    for t in tasks:
        print(f"[{t.id}] {t.name} - {t.status}")

def mark_done(tasks: list[Task]) -> None:
    try:
        task_id = int(input("Введите номер задачи: "))
        mark_done_logic(tasks, task_id)
        print("Статус обновлен.")
    except ValueError:
        print("Ошибка: номер задачи должен быть целым числом.Попробуйте снова")

def delete_task(tasks: list[Task]) -> None:
    try:
        task_id = int(input("Введите номер задачи для удаления: "))
        delete_task_logic(tasks, task_id)
        print("Задача удалена.")
    except ValueError:
        print("Ошибка: номер задачи должен быть целым числом.Попробуйте снова.")

def main() -> None:
    tasks: list[Task] = []
    while True:
        show_menu()
        choice = input("Выберите пункт меню: ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            show_help()
        elif choice == "6":
            print("До свидания! Спасибо за использование менеджера задач.")
            break
        else:
            print("Неверный пункт меню. Попробуйте снова.")

if __name__ == "__main__":
    main()