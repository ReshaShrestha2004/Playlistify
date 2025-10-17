class Song:
    def __init__(self, title, artist, album, duration, genre, year=None):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration 
        self.genre = genre
        self.year = year

    def __str__(self):
        duration_str = self.format_duration()
        year_str = f" ({self.year})" if self.year else ""
        return f"{self.title} by {self.artist} - {self.album}{year_str} [{duration_str}] ({self.genre})"

    def __repr__(self):
        return f"Song('{self.title}', '{self.artist}', '{self.album}', {self.duration}, '{self.genre}', {self.year})"

    def __eq__(self, other):
        if not isinstance(other, Song):
            return False
        return (self.title.lower() == other.title.lower() and 
                self.artist.lower() == other.artist.lower())

    def __hash__(self):
        return hash((self.title.lower(), self.artist.lower()))

    def format_duration(self):
        minutes = self.duration // 60
        seconds = self.duration % 60
        return f"{minutes}:{seconds:02d}"

    def to_dict(self):
        return {
            'title': self.title,
            'artist': self.artist,
            'album': self.album,
            'duration': self.duration,
            'genre': self.genre,
            'year': self.year
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data['title'],
            artist=data['artist'],
            album=data['album'],
            duration=data['duration'],
            genre=data['genre'],
            year=data.get('year')
        )

    def matches_search(self, search_term):
        search_term = search_term.lower()
        return (search_term in self.title.lower() or 
                search_term in self.artist.lower() or 
                search_term in self.album.lower())