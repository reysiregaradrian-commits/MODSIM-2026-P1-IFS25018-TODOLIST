from services.TodoService import TodoService
from untils.InputUtil import InputUtil

class TodoView:
    def __init__(self, todo_service: TodoService):
        self.todo_service = todo_service

    def show_todos(self):
        while True:
            self.todo_service.show_todos()

            print("\nMenu:")
            print("1. Tambah")
            print("2. Ubah")
            print("3. Cari")
            print("4. Urutkan")
            print("5. Hapus")
            print("x. Keluar")

            choice = InputUtil.input("Pilih")
            stop = False

            if choice == "1":
                self.add_todo()
            elif choice == "2":
                self.update_todo()
            elif choice == "3":
                self.search_todo()
            elif choice == "4":
                self.sort_todo()
            elif choice == "5":
                self.remove_todo()
            elif choice.lower() == "x":
                stop = True
            else:
                print("[!] Pilihan tidak dimengerti.")

            if stop:
                break

            print()

    def add_todo(self):
        print("[Menambah Todo]")
        title = InputUtil.input("Judul (x Jika Batal)")
        if title.lower() != "x":
            self.todo_service.add_todo(title)

    def remove_todo(self):
        print("[Menghapus Todo]")
        str_id = InputUtil.input("[ID Todo] yang dihapus (x Jika Batal)")
        if str_id.lower() != "x":
            try:
                todo_id = int(str_id)
                self.todo_service.remove_todo(todo_id)
            except ValueError:
                print("[!] ID harus berupa angka.")

    def update_todo(self):
        print("[Mengubah Todo]")
        # TODO: implement update functionality
        pass

    def search_todo(self):
        print("[Mencari Todo]")
        # TODO: implement search functionality
        pass

    def sort_todo(self):
        print("[Mengurutkan Todo]")
        # TODO: implement sort functionality
        pass

def update_todo(self, id: int, new_title: str):
        success = self.todo_repository.update_todo(id, new_title)
        if not success:
             print(f"[!] Gagal mengubah todo dengan ID: {id}. ID tidak ditemukan.")
        else:
             print(f"[v] Berhasil mengubah todo ID: {id}")

    # 2. Fitur Search [cite: 1111]
def search_todo(self, keyword: str):
    todos = self.todo_repository.get_all_todos()
    # Filter todo yang judulnya mengandung keyword (case insensitive)
    result = [todo for todo in todos if keyword.lower() in todo.title.lower()]
    
    print(f"Hasil Pencarian '{keyword}':")
    if not result:
        print(" - Tidak ditemukan.")
    else:
        for todo in result:
            print(todo)
# 3. Fitur Sort [cite: 1110]
def sort_todo(self):
    todos = self.todo_repository.get_all_todos()
    if not todos:
        print(" - Data kosong, tidak bisa diurutkan.")
        return
    # Mengurutkan list secara in-place berdasarkan title
    todos.sort(key=lambda x: x.title.lower())
    print("[v] Daftar todo berhasil diurutkan berdasarkan judul (A-Z).")
    self.show_todos()