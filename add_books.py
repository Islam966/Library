def add_book(books):
    title = input("Введите название книги: ")
    author = input("Введите автора: ")
    year = int(input("Введите год издания: "))

    book = {
        "id": len(books) + 1,
        "title": title,
        "author": author,
        "year": year,
        "available": True
    }

    books.append(book)

    print(f"Книга «{title}» успешно добавлена!")
