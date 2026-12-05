class LibraryItem:
    def __init__(self, title, item_id, publisher):
        self.title = title
        self.item_id = item_id
        self.publisher = publisher
    def display_details(self):
        print(self.title)
        print(self.item_id)
        print(self.publisher)
    def check_availability(self):
        print("Available")

class Book(LibraryItem):
    def __init__(self, title, item_id, publisher,author, number_of_pages):
        self.number_of_pages = number_of_pages
        self.author = author
        super().__init__(title, item_id, publisher)
    def display_book_detail(self):
        print(self.number_of_pages)
        print(self.author)
        print(self.title)
        print(self.publisher)
        print(self.item_id)
class Magazine(LibraryItem):
    def __init__(self, title, item_id, publisher,issue_number, publication_month):
        self.issue_number = issue_number
        self.publication_month = publication_month
        super().__init__(title, item_id, publisher)
    def display_magazine_detail(self):
        print(self.publication_month)
        print(self.issue_number)
        print(self.title)
        print(self.publisher)
        print(self.item_id)

book1 = Book("harry potter", 123456, "BSU library", "JK Rowling", 500)
magazine1 = Magazine("people magazine", 654321, "BSU Library", 5, "December")

book1.display_book_detail()
magazine1.display_magazine_detail()