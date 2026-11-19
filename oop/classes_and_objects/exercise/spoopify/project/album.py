from project.song import Song


class Album:
    def __init__(self, name: str, *args):
        self.name = name
        self.songs: list[Song] = list(args)
        self.published = False

    def add_song(self, song: Song) -> str:
        if song.single:
            return f"Cannot add {song.name}. It's a single"
        if self.published:
            return "Cannot add songs. Album is published."
        if song in self.songs:
            return f"Song is already in the album."
        self.songs.append(song)
        return f"Song {song.name} has been added to the album {self.name}."

    def remove_song(self, song_name: str):
        song = next((s for s in self.songs if s.name == song_name), None)
        if self.published:
            return "Cannot remove songs. Album is published."
        if song not in self.songs:
            return "Song is not in the album."
        if song:
            self.songs.remove(song)
            return f"Removed song {song_name} from album {self.name}."

    def publish(self):
        if self.published:
            return f"Album {self.name} is already published."
        self.published = True
        return f'Album {self.name} has been published.'

    def details(self):
        result = f'Album {self.name}\n'
        for song in self.songs:
            result += f'== {song.get_info()}\n'
        return result


