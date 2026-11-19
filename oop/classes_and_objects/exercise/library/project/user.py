class User:
    def __init__(self, user_id: int, username: str):
        self.user_id = user_id
        self.username = username
        self.books: list = []

    def info(self) -> str: #TODO
        pass

    def __str__(self) -> str:
        pass