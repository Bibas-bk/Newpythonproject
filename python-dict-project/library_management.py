bookdetails={"munamadan":"Laxmi parsad devkota","Harry Potter": "J.K. Rowling",
    "The Alchemist": "Paulo Coelho",
    "The Great Gatsby": "F. Scott Fitzgerald",
    "Pride and Prejudice": "Jane Austen",
    "Romeo and Juliet": "William Shakespeare",
    "Hamlet": "William Shakespeare",
    "The Hobbit": "J.R.R. Tolkien",
    "The Lord of the Rings": "J.R.R. Tolkien",
    "Wings of Fire": "A.P.J. Abdul Kalam",
    "The Diary of a Young Girl": "Anne Frank",
    "Animal Farm": "George Orwell",
    "1984": "George Orwell",
    "The Kite Runner": "Khaled Hosseini",
    "A Tale of Two Cities": "Charles Dickens",
    "The Old Man and the Sea": "Ernest Hemingway",
    "The Adventures of Sherlock Holmes": "Arthur Conan Doyle",
    "Murder on the Orient Express": "Agatha Christie",
    "The Little Prince": "Antoine de Saint-Exupery",
    "Think and Grow Rich": "Napoleon Hill",
    "Rich Dad Poor Dad": "Robert Kiyosaki"
             }
available=list(bookdetails.keys())
booked=[]

print("Search for a book")
search=input("enter a name of book to search")
if search in bookdetails.keys():
    print("book is available ")
else:
    print("book is not available now")

print("Printing all book details")
print(bookdetails)

print("Adding new book to library store")
bookname=input("enter a name of book")
author=input("enter a name of author")
if bookname not in bookdetails.keys():
    bookdetails.upadate({bookname:author})
    print("book added sucessfully")
else:
    print("book already exists");

