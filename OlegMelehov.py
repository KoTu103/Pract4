from abc import ABC, abstractmethod

# файлы данных
BOOKS_FILE = "books.txt"
USERS_FILE = "users.txt"


# абстрактный класс
class Person(ABC):
    def __init__(self, name):
        self._name = name

    @abstractmethod
    def get_role(self):
        pass

    def get_name(self):
        return self._name


# пользователь
class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self._borrowed_books = []

    def get_role(self):
        return "User"

    def borrow_book(self, book):
        self._borrowed_books.append(book)

    def return_book(self, book):
        self._borrowed_books.remove(book)

    def get_books(self):
        return self._borrowed_books


# библиотекарь
class Librarian(Person):
    def get_role(self):
        return "Librarian"


# книга
class Book:
    def __init__(self, title, author, status="available", borrower=""):
        self.title = title
        self.author = author
        self.status = status
        self.borrower = borrower


# библиотека
class Library:
    def __init__(self):
        self.books = []
        self.users = []
        self.load_data()

    # загрузка данных
    def load_data(self):
        try:
            with open(BOOKS_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    title, author, status, borrower = line.strip().split(";")
                    self.books.append(Book(title, author, status, borrower))
        except FileNotFoundError:
            pass

        try:
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    name, books = line.strip().split(";")
                    user = User(name)
                    if books:
                        user._borrowed_books = books.split(",")
                    self.users.append(user)
        except FileNotFoundError:
            pass

    # сохранение данных
    def save_data(self):
        with open(BOOKS_FILE, "w", encoding="utf-8") as f:
            for b in self.books:
                f.write(f"{b.title};{b.author};{b.status};{b.borrower}\n")

        with open(USERS_FILE, "w", encoding="utf-8") as f:
            for u in self.users:
                books = ",".join(u.get_books())
                f.write(f"{u.get_name()};{books}\n")

    # функции библиотекаря
    def add_book(self, title, author):
        self.books.append(Book(title, author))

    def remove_book(self, title):
        self.books = [b for b in self.books if b.title != title]

    def register_user(self, name):
        self.users.append(User(name))

    def list_users(self):
        for u in self.users:
            print(u.get_name())

    def list_books(self):
        for b in self.books:
            print(f"{b.title} | {b.author} | {b.status}")

    # функции пользователя
    def available_books(self):
        for b in self.books:
            if b.status == "available":
                print(f"{b.title} | {b.author}")

    def borrow_book(self, user, title):
        for b in self.books:
            if b.title == title:
                if b.status == "available":
                    b.status = "borrowed"
                    b.borrower = user.get_name()
                    user.borrow_book(title)
                else:
                    print("Книга уже выдана")
                return

    def return_book(self, user, title):
        for b in self.books:
            if b.title == title and b.borrower == user.get_name():
                b.status = "available"
                b.borrower = ""
                user.return_book(title)
                return


# запуск программы
def main():
    library = Library()

    role = input("1 библиотекарь 2 пользователь ")

    if role == "1":
        while True:
            print(
                "1 добавить 2 удалить 3 пользователь 4 список пользователей 5 список книг 0 выход"
            )
            choice = input()

            if choice == "1":
                library.add_book(input("название "), input("автор "))
            elif choice == "2":
                library.remove_book(input("название "))
            elif choice == "3":
                library.register_user(input("имя "))
            elif choice == "4":
                library.list_users()
            elif choice == "5":
                library.list_books()
            elif choice == "0":
                break

    elif role == "2":
        name = input("имя ")
        user = next((u for u in library.users if u.get_name() == name), None)
        if not user:
            print("пользователь не найден")
            return

        while True:
            print("1 книги 2 взять 3 вернуть 4 мои книги 0 выход")
            choice = input()

            if choice == "1":
                library.available_books()
            elif choice == "2":
                library.borrow_book(user, input("название "))
            elif choice == "3":
                library.return_book(user, input("название "))
            elif choice == "4":
                print(user.get_books())
            elif choice == "0":
                break

    library.save_data()


if __name__ == "__main__":
    main()