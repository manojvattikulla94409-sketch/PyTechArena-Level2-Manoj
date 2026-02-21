import os

FILE_PATH = "data.txt"


class Library:

    def __init__(self):
        self.books = []
        self.load_data()

    def load_data(self):
        if not os.path.exists(FILE_PATH):
            return

        file = open(FILE_PATH, "r")
        for line in file:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(",")
            book = {
                "id": parts[0],
                "title": parts[1],
                "author": parts[2],
                "status": parts[3]
            }
            self.books.append(book)
        file.close()

    def save_data(self):
        file = open(FILE_PATH, "w")
        for book in self.books:
            line = (
                book["id"] + "," +
                book["title"] + "," +
                book["author"] + "," +
                book["status"] + "\n"
            )
            file.write(line)
        file.close()

    def add_book(self):
        book_id = input("Enter book id: ").strip()

        for book in self.books:
            if book["id"] == book_id:
                print("Book id already exists")
                return

        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()

        new_book = {
            "id": book_id,
            "title": title,
            "author": author,
            "status": "Available"
        }

        self.books.append(new_book)
        self.save_data()
        print("Book added successfully")

    def view_books(self):
        if len(self.books) == 0:
            print("No books available")
            return

        print("\nId    Title                  Author          Status")
        print("----------------------------------------------------")
        for book in self.books:
           print("{:<5} {:<22} {:<15} {:<10}".format(
                book["id"],
                book["title"],
                book["author"],
                book["status"]
                ))

    def issue_book(self):
        book_id = input("Enter book id to issue: ").strip()

        for book in self.books:
            if book["id"] == book_id:
                if book["status"] == "Issued":
                    print("Book already issued")
                    return

                book["status"] = "Issued"
                self.save_data()
                print("Book issued")
                return

        print("Book not found")

    def return_book(self):
        book_id = input("Enter book id to return: ").strip()

        for book in self.books:
            if book["id"] == book_id:
                if book["status"] == "Available":
                    print("Book is already available")
                    return

                book["status"] = "Available"
                self.save_data()
                print("Book returned")
                return

        print("Book not found")

    def delete_book(self):
        book_id = input("Enter book id to delete: ").strip()

        for book in self.books:
            if book["id"] == book_id:
                self.books.remove(book)
                self.save_data()
                print("Book deleted")
                return

        print("Book not found")


def main():
    library = Library()

    while True:
        print("\nLibrary Management System")
        print("1 Add book")
        print("2 View books")
        print("3 Issue book")
        print("4 Return book")
        print("5 Delete book")
        print("6 Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.view_books()
        elif choice == "3":
            library.issue_book()
        elif choice == "4":
            library.return_book()
        elif choice == "5":
            library.delete_book()
        elif choice == "6":
            break
        else:
            print("Invalid choice")


main()
