class Todo:
    def __init__(self, title: str="", done: bool=False):
        self.title = title
        self.done = done
    def Todo(self, title: str):
        self.title = title
        self.done = False
    def markDone(self) -> None:
        self.done = True
    def toggle(self) -> None:
        self.done = not self.done
    def isDone(self) -> bool:
        return self.done
    def __str__(self) -> str:
        status = "✓" if self.done else " "
        return f"[{status}] {self.title}"

class TodoList:
    def __init__(self, items: list=[]):
        self.items = items
    def TodoList(self):
        self.items = []
    def add(self, todo: Todo) -> None:
        self.items.append(todo)
    def remove(self, index: int) -> None:
        if 0 <= index < len(self.items):
            self.items.pop(index)
        else:
            raise IndexError("Invalid index")
    def all(self) -> list:
        return list(self.items)
    def pending(self) -> list:
        return [t for t in self.items if not t.isDone()]

class TodoUI:
    def __init__(self, todo_list: TodoList=None, todolist : uses=None):
        self.todo_list = todo_list
        self.todolist : uses = todolist : uses
    def TodoUI(self):
        self.todo_list = TodoList()
    def start(self) -> None:
        print("=== Todo App ===")
        while True:
            try:
                self.showMenu()
                choice = input("Enter choice (1-5): ").strip()
                if choice == "1":
                    self.addItem()
                elif choice == "2":
                    self.listItems()
                elif choice == "3":
                    self.toggleItem()
                elif choice == "4":
                    self.removeItem()
                elif choice == "5":
                    print("Goodbye!")
                    break
                else:
                    print("Invalid choice. Enter 1-5.")
            except KeyboardInterrupt:
                print("\\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")
    def showMenu(self) -> None:
        print("\\n--- Todo Menu ---")
        print("1. Add item")
        print("2. List items")
        print("3. Toggle item (done/undone)")
        print("4. Remove item")
        print("5. Exit")
    def getString(self, prompt: str) -> str:
        while True:
            s = input(prompt).strip()
            if s:
                return s
            print("Please enter a non-empty value.")
    def getInt(self, prompt: str) -> int:
        while True:
            try:
                return int(input(prompt).strip())
            except ValueError:
                print("Please enter a valid integer.")
    def addItem(self) -> None:
        title = self.getString("Title: ")
        self.todo_list.add(Todo(title))
        print("Added.")
    def listItems(self) -> None:
        items = self.todo_list.all()
        if not items:
            print("(no items)")
            return
        for i, t in enumerate(items):
            print(f"{i}. {t}")
    def toggleItem(self) -> None:
        self.listItems()
        items = self.todo_list.all()
        if not items:
            return
        idx = self.getInt("Index to toggle: ")
        if 0 <= idx < len(items):
            items[idx].toggle()
            print("Toggled.")
        else:
            print("Invalid index.")
    def removeItem(self) -> None:
        self.listItems()
        items = self.todo_list.all()
        if not items:
            return
        idx = self.getInt("Index to remove: ")
        try:
            self.todo_list.remove(idx)
            print("Removed.")
        except IndexError:
            print("Invalid index.")

if __name__ == "__main__":
    todo_list = TodoList()
    try:
        todo_ui = TodoUI(todo_list)
    except TypeError:
        todo_ui = TodoUI()
    if hasattr(todo_ui, 'todo_list') and getattr(todo_ui, 'todo_list', None) is None:
        setattr(todo_ui, 'todo_list', todo_list)
    if hasattr(todo_ui, 'start') and callable(getattr(todo_ui, 'start')):
        todo_ui.start()

