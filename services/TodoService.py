
from entities.Todo import Todo
from repositories.TodoRepository import TodoRepository

class TodoService():
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository

    def show_todos(self):
        todos = self.todo_repository.get_all_todos()
        print("Daftar Todo:")
        if not todos:
            print("- Data todo belum tersedia!")
            return

        for counter, todo in enumerate(todos, start=1):
            print(todo)

    def add_todo(self, title: str):
        new_todo = Todo(title=title)
        self.todo_repository.add_todo(new_todo)

    def remove_todo(self, id: int):
        success = self.todo_repository.remove_todo(id)
        if not success:
            print(f"[!] Gagal menghapus todo dengan ID: {id}.")
    def update_todo(self, id: int, new_title: str):
            success = self.todo_repository.update_todo(id, new_title)
            if not success:
                print(f"[!] Gagal mengubah todo dengan ID: {id}. ID tidak ditemukan.")
            else:
                print(f"[v] Berhasil mengubah todo ID: {id}")

    def search_todo(self, keyword: str):
        todos = self.todo_repository.get_all_todos()
        result = [todo for todo in todos if keyword.lower() in todo.title.lower()]
        
        print(f"Hasil Pencarian '{keyword}':")
        if not result:
            print(" - Tidak ditemukan.")
        else:
            for todo in result:
                print(todo)
    def sort_todo(self):
        todos = self.todo_repository.get_all_todos()
        if not todos:
            print(" - Data kosong, tidak bisa diurutkan.")
            return
        todos.sort(key=lambda x: x.title.lower())
        print("[v] Daftar todo berhasil diurutkan berdasarkan judul (A-Z).")
        self.show_todos()
    
    def update_todo(self, id: int, title: str, is_finished: bool):
        success = self.todo_repository.update_todo(id, title, is_finished)
        if not success:
            print(f"[!] Todo dengan ID {id} tidak ditemukan.")

    def update_todo(self):
        print("[Mengubah Todo]")
        str_id = InputUtil.input("ID Todo (x Jika Batal)")
        if str_id.lower() == "x":
            return

        try:
            todo_id = int(str_id)
            title = InputUtil.input("Judul Baru")
            status = InputUtil.input("Status (1=Selesai, 0=Belum)")

            is_finished = True if status == "1" else False
            self.todo_service.update_todo(todo_id, title, is_finished)

        except ValueError:
            print("[!] ID harus berupa angka.")

    def search_todo(self, keyword: str):
        todos = self.todo_repository.get_all_todos()
        results = [todo for todo in todos if keyword.lower() in todo.title.lower()]

        print("Hasil Pencarian:")
        if not results:
            print("- Todo tidak ditemukan.")
        else:
            for todo in results:
                print(todo)

    def sort_todo(self, criteria: str):
        todos = self.todo_repository.get_all_todos()

        if criteria == "1":
            todos.sort(key=lambda todo: todo.id)
        elif criteria == "2":
            todos.sort(key=lambda todo: todo.title.lower())
        elif criteria == "3":
            todos.sort(key=lambda todo: todo.is_finished)
        else:
            print("[!] Kriteria tidak dikenali.")

