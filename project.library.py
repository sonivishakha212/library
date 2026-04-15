books=[]
issued_books=[]
def add_book():
    book=input('enter the book  name:')
    books.append(book)
    print(book,'added successfully')
def show_books():
    if len(books)==0:
        print('no books available')
    else:
        print('available books')
        for b in books:
            print(b)
def issue_book():
    book=input('enter the book name')
    if book in books:
        issued_books.append(book)
        books.remove(book)
        print(book,'issued successfully')
    else:
        print('book is not available')
def return_book():
    book=input('enter the book name')
    if book  in issued_books:
        issued_books.remove(book)
        books.append(book)
        print(book,'book is returned')
    else:
        print(book,'is not  issued')                


def library ():
    while True:
        print("-"*30)
        print('Menu')
        print('1.Add book')
        print('2.Show books')
        print('3.Issue book')
        print('4.Return book')
        print('5.Exit')
        print('-'*30)
        choice=int(input("enter your choice : "))
        print("-"*30)
        if choice==1:
            add_book()
        elif choice==2:
            show_books()
        elif choice==3:
            issue_book()
        elif choice==4:
            return_book()
        elif choice==5:
            print('Thankyou!')
            break
        else:
            print("Invailed choice")
library()            
                      

