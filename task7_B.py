from task7_A import Book

class EBook(Book):
    def __init__(self, title, author, publisher, 
                 page_count, price, file_size, file_format):
        super().__init__(title, author, publisher, page_count, price)
        self.file_size = file_size
        self.file_format = file_format

    def __str__(self):
        return(
            f"{super().__str__()}\n"
            f"File Size: {self.file_size} | File Format: {self.file_format}"
        )

    @classmethod
    def average_price(cls, books: list) -> float:
        if not books:
            return None
        else:
            n = len(books)
            average = sum(book.price for book in books) / n
            return average

    def discount(self,):
        pass

    def is_format_supported(self,):
        pass

def main():
    list_of_books = []
    filepath = r"book_data.txt"
    with open(filepath, "r") as f:
        for line in f:
            fields = line.strip().split(",")
            if len(fields) == 7:
                title, author, publisher, page_count, price, file_size, file_format = fields
                book = EBook(title, author, publisher, int(page_count),
                            float(price), float(file_size), file_format)
            elif len(fields) == 5:
                title, author, publisher, page_count, price = fields
                book = Book(title, author, publisher, int(page_count), float(price))
            else:
                print(f"Skipping unexpected row: {line.strip()}")
                continue
            list_of_books.append(book)
        average = EBook.average_price(list_of_books)
    if average is None:
        print("No EBooks to average.")
    else:
        print(f"Average price: £{average:.2f}")

main()