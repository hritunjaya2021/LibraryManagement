# Book Node for Singly Linked List
class BookNode:
    def __init__(self, book_id, title, author, status="Available"):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.status = status
        self.next = None

# Linked List for Book Management
class BookList:
    def __init__(self):
        self.head = None

    def insertBook(self, book_id, title, author, status="Available"):
        new_node = BookNode(book_id, title, author, status)
        if not self.head:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
        print(f"Book '{title}' added to library.")

    def deleteBook(self, book_id):
        temp = self.head
        prev = None
        while temp:
            if temp.book_id == book_id:
                if prev:
                    prev.next = temp.next
                else:
                    self.head = temp.next
                print(f"Book ID {book_id} deleted from library.")
                return True
            prev = temp
            temp = temp.next
        print(f"Book ID {book_id} not found for deletion.")
        return False

    def searchBook(self, book_id):
        temp = self.head
        while temp:
            if temp.book_id == book_id:
                print(f"Found: {temp.title} by {temp.author}. Status: {temp.status}")
                return temp
            temp = temp.next
        print(f"Book ID {book_id} not found.")
        return None

    def displayBooks(self):
        temp = self.head
        if not temp:
            print("No books available in library.")
            return
        print("Current books in library:")
        while temp:
            print(f"ID: {temp.book_id}, Title: {temp.title}, Author: {temp.author}, Status: {temp.status}")
            temp = temp.next

# Stack for Transaction (Issue/Return Undo)
class TransactionStack:
    def __init__(self):
        self.stack = []

    def push(self, transaction):
        self.stack.append(transaction)

    def pop(self):
        if self.stack:
            return self.stack.pop()
        else:
            print("No transactions to undo.")
            return None

    def viewTransactions(self):
        if not self.stack:
            print("No transactions recorded yet.")
        else:
            print("Transaction history:")
            for t in reversed(self.stack):
                print(t)

# Library System combining List and Stack
class LibrarySystem:
    def __init__(self):
        self.booklist = BookList()
        self.transStack = TransactionStack()

    def issueBook(self, book_id):
        book = self.booklist.searchBook(book_id)
        if book and book.status == "Available":
            book.status = "Issued"
            self.transStack.push(f"Issue {book_id}")
            print(f"Book {book.title} issued successfully.")
        elif book:
            print(f"Book {book.title} is already issued.")

    def returnBook(self, book_id):
        book = self.booklist.searchBook(book_id)
        if book and book.status == "Issued":
            book.status = "Available"
            self.transStack.push(f"Return {book_id}")
            print(f"Book {book.title} returned successfully.")
        elif book:
            print(f"Book {book.title} was not issued.")

    def undoTransaction(self):
        last_trans = self.transStack.pop()
        if last_trans:
            action, book_id_str = last_trans.split()
            book_id = int(book_id_str)
            book = self.booklist.searchBook(book_id)
            if action == "Issue" and book:
                book.status = "Available"
                print(f"Undo: Book {book_id} marked as Available.")
            elif action == "Return" and book:
                book.status = "Issued"
                print(f"Undo: Book {book_id} marked as Issued.")

    def viewTransactions(self):
        self.transStack.viewTransactions()

# Sample usage according to assignment
if __name__ == "__main__":
    system = LibrarySystem()
    system.booklist.insertBook(1, "The Hobbit", "J.R.R. Tolkien")
    system.booklist.insertBook(2, "To Kill a Mockingbird", "Harper Lee")
    system.booklist.displayBooks()
    system.issueBook(1)
    system.booklist.displayBooks()
    system.returnBook(1)
    system.booklist.displayBooks()
    system.undoTransaction()
    system.booklist.displayBooks()
    system.viewTransactions()
