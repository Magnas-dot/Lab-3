##4. Write a function book_info(title, author, year) that prints book details.Call the function using
##keyword arguments in different orders.

def book_info(title,author,year,**kwargs):
    print("----Book Details----")
    print(f"Book Title:{title}")
    print(f"Author Name:{author}")
    print(f"Year of release:{year}")
    print(f"Remaining Details:{kwargs}")

book_info("One Piece","Echiro Oda",1995,Gener=("sci-fi,adventure"),studio="Toe Animation")
    
