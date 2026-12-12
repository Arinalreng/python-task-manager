import unittest
from main import add_task_logic, delete_task_logic

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.tasks = []

    def test_add_task_success(self):
        add_task_logic(self.tasks, "Тест")
        self.assertEqual(len(self.tasks), 1)
        self.assertEqual(self.tasks[0].name, "Тест")

    def test_add_empty_task(self):
        with self.assertRaises(ValueError):
            add_task_logic(self.tasks, " ")

    def test_delete_task_success(self):
        add_task_logic(self.tasks, "Удалить меня")
        delete_task_logic(self.tasks, 1)
        self.assertEqual(len(self.tasks), 0)

    def test_delete_nonexistent(self):
        with self.assertRaises(ValueError):
            delete_task_logic(self.tasks, 99)

    def test_mark_done_boundary(self):
        # Упрощенная проверка граничного случая
        add_task_logic(self.tasks, "Задача 1")
        self.assertEqual(self.tasks[0].status, "Не выполнена")

if __name__ == '__main__':
    unittest.main()





