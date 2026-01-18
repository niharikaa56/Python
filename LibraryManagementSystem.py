class Library:
    def __init__(self):
        self.noBooks=0
        self.Books=[]

    def addBook(self,book):
        self.Books.append(book)
        self.noBooks=len(self.Books)

    def showiNfo(self):
        print(f"the library has {self.noBooks} books")

li=Library()
li.addBook("Harry Potter1")
li.addBook("Harry Potter2")
li.addBook("Harry Potter3")
li.addBook("Harry Potter4")
li.showiNfo()