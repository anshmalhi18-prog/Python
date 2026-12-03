class book:
    def __init__(self,title, author, is_borrowed):
        self.title=title
        self.author=author
        self.is_borrowed=is_borrowed
        is_borrowed=False

    def borrow(): 
        input(print("Would you like to borrow this book(Y/N): "))

    def return_book():
        print("Please return the book that you borrowed")

obj1=book("Harry Potter","JK Rowling",False)
print(obj1)
print(obj1.borrow)