import heapq
from collections import deque
import random

def filter_by_artist(song_library, artist_name):
    if not song_library or not artist_name:
        return []
    
    filtered_songs = []
    artist_lower = artist_name.lower().strip()
    
    for song in song_library:
        if artist_lower in song.artist.lower():
            filtered_songs.append(song)
    
    return filtered_songs

def filter_by_genre(song_library, genre_name):
    if not song_library or not genre_name:
        return []
    
    filtered_songs = []
    genre_lower = genre_name.lower().strip()
    
    for song in song_library:
        if genre_lower in song.genre.lower():
            filtered_songs.append(song)
    
    return filtered_songs

def filter_by_year(song_library, year):
    if not song_library or not year:
        return []
    
    filtered_songs = []
    for song in song_library:
        if song.year == year:
            filtered_songs.append(song)
    
    return filtered_songs


def recursive_shuffle(songs):
    if len(songs) <= 1:
        return songs
    
    if len(songs) == 1:
        return songs

    
    random_index = random.randint(0, len(songs) - 1)
    
    picked_song = songs.pop(random_index)
    
    shuffled_rest = recursive_shuffle(songs)
    
    shuffled_rest.append(picked_song)
    
    return shuffled_rest


class ListeningHistory:
    
    def __init__(self, max_size=50):
        self.history = []
        self.max_size = max_size
    
    def add_to_history(self, song):
        if song in self.history:
            self.history.remove(song)
        
        self.history.append(song)
        
        if len(self.history) > self.max_size:
            self.history.pop(0)
    
    def get_last_played(self):
        return self.history[-1] if self.history else None
    
    def remove_last_played(self):
        return self.history.pop() if self.history else None
    
    def view_history(self, count=10):
        return list(reversed(self.history[-count:])) if len(self.history) > 0 else []
    
    def clear_history(self):
        self.history.clear()
    
    def is_empty(self):
        return len(self.history) == 0
    
    def size(self):
        return len(self.history)
    
    def contains(self, song):
        return song in self.history
    
    def get_all_history(self):
        return self.history.copy()


class PlayQueue:
    
    def __init__(self):
        self.queue = deque()
    
    def add_to_queue(self, song):
        self.queue.append(song)
    
    def add_song_next(self, song):
        self.queue.appendleft(song)
    
    def get_next_song(self):
        return self.queue.popleft() if self.queue else None
    
    def peek_next(self):
        return self.queue[0] if self.queue else None
    
    def remove_song(self, song):
        try:
            self.queue.remove(song)
            return True
        except ValueError:
            return False
    
    def view_queue(self):
        return list(self.queue)
    
    def clear_queue(self):
        self.queue.clear()
    
    def is_empty(self):
        return len(self.queue) == 0
    
    def size(self):
        return len(self.queue)
    
    def contains(self, song):
        return song in self.queue
    
    def move_to_front(self, song):
        if self.remove_song(song):
            self.add_song_next(song)
            return True
        return False


class PartyQueue:
    
    def __init__(self):
        self.heap = []  
        self.songs_votes = {}  
        self.is_active = False
        self.entry_counter = 0
    
    def toggle_party_mode(self):
        self.is_active = not self.is_active
        return self.is_active
    
    def add_song(self, song, initial_votes=1):
        if song in self.songs_votes:
            self.vote_for_song(song, initial_votes)
        else:
            self.songs_votes[song] = initial_votes
            heapq.heappush(self.heap, (-initial_votes, self.entry_counter, song))
            self.entry_counter += 1
    
    def vote_for_song(self, song, votes=1):
        if song in self.songs_votes:
            self.songs_votes[song] += votes
            heapq.heappush(self.heap, (-self.songs_votes[song], self.entry_counter, song))
            self.entry_counter += 1
            return True
        return False
    
    def get_next_song(self):
        while self.heap:
            neg_votes, _, song = heapq.heappop(self.heap)
            current_votes = self.songs_votes.get(song, 0)
            
            if -neg_votes == current_votes and current_votes > 0:
                del self.songs_votes[song]
                return song
        
        return None
    
    def peek_next(self):
        while self.heap:
            neg_votes, _, song = self.heap[0]
            current_votes = self.songs_votes.get(song, 0)
            
            if -neg_votes == current_votes and current_votes > 0:
                return song
            else:
                heapq.heappop(self.heap)
        
        return None
    
    def remove_song(self, song):
        if song in self.songs_votes:
            del self.songs_votes[song]
            return True
        return False
    
    def view_party_queue(self):
        songs_with_votes = [(song, votes) for song, votes in self.songs_votes.items()]
        songs_with_votes.sort(key=lambda x: x[1], reverse=True)
        return songs_with_votes
    
    def get_song_votes(self, song):
        return self.songs_votes.get(song, 0)
    
    def clear_queue(self):
        self.heap.clear()
        self.songs_votes.clear()
        self.entry_counter = 0
    
    def is_empty(self):
        return len(self.songs_votes) == 0
    
    def size(self):
        return len(self.songs_votes)
    
    def total_votes(self):
        return sum(self.songs_votes.values())
    
    def is_party_mode_active(self):
        return self.is_active
    
    def get_top_songs(self, count=5):
        songs_with_votes = self.view_party_queue()
        return songs_with_votes[:count]
    
    def contains(self, song):
        return song in self.songs_votes


def sort_songs_by_title(song_library):
    return sorted(song_library, key=lambda song: song.title.lower())

def sort_songs_by_artist(song_library):
    return sorted(song_library, key=lambda song: song.artist.lower())

def sort_songs_by_duration(song_library, reverse=False):
    return sorted(song_library, key=lambda song: song.duration, reverse=reverse)