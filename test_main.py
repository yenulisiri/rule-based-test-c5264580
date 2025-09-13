import unittest
from unittest.mock import patch, call
from main import Todo, TodoList, TodoUI

class TestTodo(unittest.TestCase):
    def test_todo_creation(self):
        todo = Todo("Buy groceries")
        self.assertEqual(todo.title, "Buy groceries")
        self.assertFalse(todo.done)

    def test_todo_creation_with_done(self):
        todo = Todo("Walk the dog", True)
        self.assertEqual(todo.title, "Walk the dog")
        self.assertTrue(todo.done)

    def test_mark_done(self):
        todo = Todo("Pay bills")
        todo.markDone()
        self.assertTrue(todo.isDone())

    def test_toggle(self):
        todo = Todo("Clean house")
        todo.toggle()
        self.assertTrue(todo.isDone())
        todo.toggle()
        self.assertFalse(todo.isDone())

    def test_is_done(self):
        todo = Todo("Do laundry", True)
        self.assertTrue(todo.isDone())
        todo = Todo("Wash car", False)
        self.assertFalse(todo.isDone())

    def test_str_representation(self):
        todo = Todo("Write code", True)
        self.assertEqual(str(todo), "[] Write code")
        todo = Todo("Read book", False)
        self.assertEqual(str(todo), "[ ] Read book")

class TestTodoList(unittest.TestCase):
    def setUp(self):
        self.todo_list = TodoList()

    def test_add_todo(self):
        todo = Todo("Buy milk")
        self.todo_list.add(todo)
        self.assertEqual(len(self.todo_list.items), 1)
        self.assertEqual(self.todo_list.items[0], todo)

    def test_remove_todo(self):
        todo1 = Todo("Walk dog")
        todo2 = Todo("Feed cat")
        self.todo_list.add(todo1)
        self.todo_list.add(todo2)
        self.todo_list.remove(0)
        self.assertEqual(len(self.todo_list.items), 1)
        self.assertEqual(self.todo_list.items[0], todo2)

    def test_remove_todo_invalid_index(self):
        with self.assertRaises(IndexError):
            self.todo_list.remove(0)

        todo = Todo("Buy groceries")
        self.todo_list.add(todo)
        with self.assertRaises(IndexError):
            self.todo_list.remove(1)
        with self.assertRaises(IndexError):
            self.todo_list.remove(-1)

    def test_all_todos(self):
        todo1 = Todo("Do homework")
        todo2 = Todo("Watch movie")
        self.todo_list.add(todo1)
        self.todo_list.add(todo2)
        all_todos = self.todo_list.all()
        self.assertEqual(len(all_todos), 2)
        self.assertEqual(all_todos[0], todo1)
        self.assertEqual(all_todos[1], todo2)

    def test_pending_todos(self):
        todo1 = Todo("Pay bills", True)
        todo2 = Todo("Clean room", False)
        todo3 = Todo("Learn Python", False)
        self.todo_list.add(todo1)
        self.todo_list.add(todo2)
        self.todo_list.add(todo3)
        pending_todos = self.todo_list.pending()
        self.assertEqual(len(pending_todos), 2)
        self.assertEqual(pending_todos[0], todo2)
        self.assertEqual(pending_todos[1], todo3)

class TestTodoUI(unittest.TestCase):
    def setUp(self):
        self.todo_list = TodoList()
        self.todo_ui = TodoUI(self.todo_list)

    @patch('builtins.input', return_value="Test Title")
    def test_get_string_valid_input(self, mock_input):
        result = self.todo_ui.getString("Enter title: ")
        self.assertEqual(result, "Test Title")

    @patch('builtins.input', side_effect=["", " ", "Valid Title"])
    @patch('builtins.print')
    def test_get_string_empty_input(self, mock_print, mock_input):
        result = self.todo_ui.getString("Enter title: ")
        self.assertEqual(result, "Valid Title")
        mock_print.assert_called_with("Please enter a non-empty value.")

    @patch('builtins.input', return_value="123")
    def test_get_int_valid_input(self, mock_input):
        result = self.todo_ui.getInt("Enter index: ")
        self.assertEqual(result, 123)

    @patch('builtins.input', side_effect=["abc", "456"])
    @patch('builtins.print')
    def test_get_int_invalid_input(self, mock_print, mock_input):
        result = self.todo_ui.getInt("Enter index: ")
        self.assertEqual(result, 456)
        mock_print.assert_called_with("Please enter a valid integer.")

    @patch('builtins.input', return_value="New Todo")
    @patch('builtins.print')
    def test_add_item(self, mock_print, mock_input):
        self.todo_ui.addItem()
        self.assertEqual(len(self.todo_list.items), 1)
        self.assertEqual(self.todo_list.items[0].title, "New Todo")
        mock_print.assert_called_with("Added.")

    @patch('builtins.print')
    def test_list_items_empty(self, mock_print):
        self.todo_ui.listItems()
        mock_print.assert_called_with("(no items)")

    @patch('builtins.print')
    def test_list_items_non_empty(self, mock_print):
        self.todo_list.add(Todo("Task 1", True))
        self.todo_list.add(Todo("Task 2", False))
        self.todo_ui.listItems()
        calls = [call('0. [] Task 1'), call('1. [ ] Task 2')]
        mock_print.assert_has_calls(calls)

    @patch('builtins.input', return_value="0")
    @patch('builtins.print')
    def test_toggle_item_valid_index(self, mock_print, mock_input):
        self.todo_list.add(Todo("Task 1", False))
        self.todo_ui.toggleItem()
        self.assertTrue(self.todo_list.items[0].isDone())
        mock_print.assert_called_with("Toggled.")

    @patch('builtins.input', return_value="99")
    @patch('builtins.print')
    def test_toggle_item_invalid_index(self, mock_print, mock_input):
        self.todo_list.add(Todo("Task 1", False))
        self.todo_ui.toggleItem()
        mock_print.assert_called_with("Invalid index.")

    @patch('builtins.print')
    def test_toggle_item_empty_list(self, mock_print):
        self.todo_ui.toggleItem()
        self.assertFalse(mock_print.called)

    @patch('builtins.input', return_value="0")
    @patch('builtins.print')
    def test_remove_item_valid_index(self, mock_print, mock_input):
        self.todo_list.add(Todo("Task 1"))
        self.todo_ui.removeItem()
        self.assertEqual(len(self.todo_list.items), 0)
        mock_print.assert_called_with("Removed.")

    @patch('builtins.input', return_value="99")
    @patch('builtins.print')
    def test_remove_item_invalid_index(self, mock_print, mock_input):
        self.todo_list.add(Todo("Task 1"))
        self.todo_ui.removeItem()
        self.assertEqual(len(self.todo_list.items), 1)
        mock_print.assert_called_with("Invalid index.")

    @patch('builtins.print')
    def test_remove_item_empty_list(self, mock_print):
        self.todo_ui.removeItem()
        self.assertFalse(mock_print.called)

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['1', 'test item', '5'])
    def test_start_add_and_exit(self, mock_input, mock_print):
        with self.assertRaises(SystemExit) as cm:
            self.todo_ui.start()
        self.assertEqual(cm.exception.code, None)
        self.assertEqual(len(self.todo_list.items), 1)
        self.assertEqual(self.todo_list.items[0].title, "test item")

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['2', '5'])
    def test_start_list_and_exit(self, mock_input, mock_print):
        with self.assertRaises(SystemExit) as cm:
            self.todo_ui.start()
        self.assertEqual(cm.exception.code, None)
        mock_print.assert_called_with("(no items)")

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['3', '5'])
    def test_start_toggle_and_exit(self, mock_input, mock_print):
        with self.assertRaises(SystemExit) as cm:
            self.todo_ui.start()
        self.assertEqual(cm.exception.code, None)

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['4', '5'])
    def test_start_remove_and_exit(self, mock_input, mock_print):
        with self.assertRaises(SystemExit) as cm:
            self.todo_ui.start()
        self.assertEqual(cm.exception.code, None)

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['invalid', '5'])
    def test_start_invalid_input(self, mock_input, mock_print):
        with self.assertRaises(SystemExit) as cm:
            self.todo_ui.start()
        self.assertEqual(cm.exception.code, None)
        mock_print.assert_called_with("Invalid choice. Enter 1-5.")

    @patch('builtins.print')
    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    def test_start_keyboard_interrupt(self, mock_input, mock_print):
        with self.assertRaises(SystemExit) as cm:
            self.todo_ui.start()
        self.assertEqual(cm.exception.code, None)
        mock_print.assert_called_with('\\nGoodbye!')

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['1','title','2','5'])
    def test_integration(self,mock_input,mock_print):
        with self.assertRaises(SystemExit) as cm:
            self.todo_ui.start()
        self.assertEqual(cm.exception.code, None)
        calls = [call('\n--- Todo Menu ---'), call('1. Add item'), call('2. List items'), call('3. Toggle item (done/undone)'), call('4. Remove item'), call('5. Exit')]
        mock_print.assert_has_calls(calls)