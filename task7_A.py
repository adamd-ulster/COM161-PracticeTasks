class Book:
    def __init__(self, title, author, publisher, page_count, price):
        self.title = title
        self.author = author
        self.publisher = publisher
        self.page_count = page_count
        self.price = price

    def __str__(self):
        return (f"Title: {self.title}, Author: {self.author}, Publisher: {self.publisher}\nPages: {self.page_count}, Price: {self.price}")

def add_book(output_filepath):
    with open(output_filepath, "a") as out_file:
        print("Adding a book..\n")
        add_title = input(str("Enter a book title: "))
        add_author = input(str("Enter the author: "))
        add_pub = input(str("Enter the publisher: "))
        add_pagecount = int(input("Enter the number of pages: "))
        add_price = float(input("Enter a book price: "))
        book_details = ["\n", add_title, add_author, add_pub, add_pagecount, add_price]
        for line in book_details:
            out_file.write(str(line) + ",")
        out_file.close()
        print(f"{add_title} book added\nAuthor: {add_author}, Publisher: {add_pub}")
        
def main():
    books = []
    output_filepath = r"book_data.txt"
    keep_going = input(str("Would you like to add a book? (y/n)"))
    while keep_going == "y":
        add_book(output_filepath)
        keep_going = input(str("Would you like to add another book? (y/n): "))
    try:
        with open(output_filepath, "r") as file:
            for books in file:
                if len(books) >= 5:
                    fields = books[:5].strip().split(",")
                    title, author, publisher, page_count, price = fields
                    book = Book(title, author, publisher, page_count, price)
                    books.append(book)
            print(f"BOOKS OBJECT LIST:\n")
            for i in range(len(books)):
                print(f"{books[i].__str__()}\n")
    except ValueError as e:
        print(f"Error: {e}")
    print("Goodnight")

if __name__ == "__main__":
    main()