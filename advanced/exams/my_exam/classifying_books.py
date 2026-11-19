def classify_books(*args, **kwargs):
    fiction = []
    non_fiction = []

    new = {title: isbn for isbn, title in kwargs.items()}
    for genre, title in args:
        isbn = new.get(title, "")

        if genre == "fiction":
            fiction.append((isbn, title))
        else:
            non_fiction.append((isbn, title))
    fiction.sort(key=lambda x: x[0])
    non_fiction.sort(key=lambda x: x[0], reverse=True)
    result = []
    if fiction:
        result.append('Fiction Books:')
        for isbn, title in fiction:
            result.append(f'~~~{isbn}#{title}')
    if non_fiction:
        result.append('Non-Fiction Books:')
        for isbn, title in non_fiction:
            result.append(f'***{isbn}#{title}')

    return '\n'.join(result)


print(classify_books(
    ("fiction", "Brave New World"),
    ("non_fiction", "The Art of War"),
    NF3421NN="The Art of War",
    FF1234UU="Brave New World"
))

print(classify_books(
    ("non_fiction", "The Art of War"),
    ("fiction", "The Great Gatsby"),
    ("non_fiction", "A Brief History of Time"),
    ("fiction", "Brave New World"),
    FF1234HH="The Great Gatsby",
    NF3845UU="A Brief History of Time",
    NF3421NN="The Art of War",
    FF1234UU="Brave New World"
))
