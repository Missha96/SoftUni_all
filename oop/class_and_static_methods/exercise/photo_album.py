from math import ceil
class PhotoAlbum:
    ON_PAGE = 4
    def __init__(self, pages: int):
        self.pages = pages
        self.photos: list[list[str]] = [[] for _ in range(self.pages)]

    @classmethod
    def from_photos_count(cls, photos_count: int):
        return cls(ceil(photos_count / cls.ON_PAGE))

    def add_photo(self, label: str):
        for i, page in enumerate(self.photos):
            if len(page) < self.ON_PAGE:
                page.append(label)
                return f"{label} photo added successfully on page {i + 1} slot {len(page)}"
        return 'No more free slots'

    def display(self):
        page_sep = "-" * 11 + "\n"
        result = page_sep
        for page in self.photos:
            result += " ".join("[]" for _ in page) + "\n"
            result += page_sep

        return result.strip()

album = PhotoAlbum(2)

print(album.add_photo("baby"))
print(album.add_photo("first grade"))
print(album.add_photo("eight grade"))
print(album.add_photo("party with friends"))
print(album.photos)
print(album.add_photo("prom"))
print(album.add_photo("wedding"))

print(album.display())






album = PhotoAlbum(2)

print(album.add_photo("baby"))
print(album.add_photo("first grade"))
print(album.add_photo("eight grade"))
print(album.add_photo("party with friends"))
print(album.photos)
print(album.add_photo("prom"))
print(album.add_photo("wedding"))

print(album.display())

