class Playlist:
    def __init__(self):
        self.myplaylist = []

    def add(self, track):
        self.myplaylist.append(track)

    def all(self):
        return self.myplaylist