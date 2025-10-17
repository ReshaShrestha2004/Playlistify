from utils import ListeningHistory, PlayQueue, PartyQueue
import random

class PlaylistNode:
    
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None
    
    def __str__(self):
        return str(self.song)

class LinkedPlaylist:
    
    def __init__(self, name):
        self.name = name
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
        self.loop_enabled = False
    
    def add_song(self, song):

        new_node = PlaylistNode(song)
        
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        
        self.size += 1
        return True
    
    def insert_song(self, song, position):
        if position < 0 or position > self.size:
            return False
        
        if position == self.size:
            return self.add_song(song)
        
        new_node = PlaylistNode(song)
        
        if position == 0:
            if self.head:
                new_node.next = self.head
                self.head.prev = new_node
                self.head = new_node
            else:
                self.head = new_node
                self.tail = new_node
                self.current = new_node
        else:
            current_node = self._get_node_at_position(position)
            new_node.next = current_node
            new_node.prev = current_node.prev
            current_node.prev.next = new_node
            current_node.prev = new_node
        
        self.size += 1
        return True
    
    def remove_song(self, position):
        if position < 0 or position >= self.size or self.size == 0:
            return None
        
        node_to_remove = self._get_node_at_position(position)
        removed_song = node_to_remove.song
        
        if node_to_remove == self.current:
            self.current = node_to_remove.next or node_to_remove.prev
        
        if node_to_remove.prev:
            node_to_remove.prev.next = node_to_remove.next
        else:
            self.head = node_to_remove.next
        
        if node_to_remove.next:
            node_to_remove.next.prev = node_to_remove.prev
        else:
            self.tail = node_to_remove.prev
        
        self.size -= 1
        
        if self.size == 0:
            self.head = None
            self.tail = None
            self.current = None
        
        return removed_song
    
    def _get_node_at_position(self, position):
        if position < 0 or position >= self.size:
            return None
        
        if position <= self.size // 2:
            current = self.head
            for _ in range(position):
                current = current.next
        else:
            current = self.tail
            for _ in range(self.size - 1 - position):
                current = current.prev
        
        return current
    
    def next_song(self):
        """Move to next song"""
        if not self.current:
            return None
        
        if self.current.next:
            self.current = self.current.next
        elif self.loop_enabled and self.head:
            self.current = self.head
        else:
            return None
        
        return self.current.song
    
    def previous_song(self):
        """Move to previous song"""
        if not self.current:
            return None
        
        if self.current.prev:
            self.current = self.current.prev
        elif self.loop_enabled and self.tail:
            self.current = self.tail
        else:
            return None
        
        return self.current.song
    
    def get_current_song(self):
        """Return current song without moving"""
        return self.current.song if self.current else None
    
    def move_to_position(self, position):
        """Move current pointer to specific position"""
        node = self._get_node_at_position(position)
        if node:
            self.current = node
            return node.song
        return None
    
    def find_song(self, song):
        """Find position of song in playlist"""
        current = self.head
        position = 0
        
        while current:
            if current.song == song:
                return position
            current = current.next
            position += 1
        
        return -1  # Not found
    
    def shuffle_playlist(self):
        """Shuffle the playlist by converting to list and back"""
        if self.size <= 1:
            return
        
        songs = []
        current = self.head
        while current:
            songs.append(current.song)
            current = current.next
        
        random.shuffle(songs)
        
        current_song = self.get_current_song()
        self._rebuild_from_list(songs)
        
        if current_song:
            new_position = self.find_song(current_song)
            if new_position != -1:
                self.move_to_position(new_position)
    
    def _rebuild_from_list(self, songs):
        """Helper to rebuild playlist from list of songs"""
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
        
        for song in songs:
            self.add_song(song)
    
    def loop_playlist(self, enable=True):
        """Enable/disable playlist looping"""
        self.loop_enabled = enable
    
    def get_playlist_duration(self):
        """Calculate total playlist duration"""
        total = 0
        current = self.head
        while current:
            total += current.song.duration
            current = current.next
        return total
    
    def display_playlist(self, show_position=True):
        """Display all songs with current position marked"""
        if self.size == 0:
            print(f"\nPlaylist '{self.name}' is empty.")
            return
        
        print(f"\n=== Playlist: {self.name} ===")
        print(f"Total Songs: {self.size}")
        
        hours = self.get_playlist_duration() // 3600
        minutes = (self.get_playlist_duration() % 3600) // 60
        print(f"Total Duration: {hours}h {minutes}m")
        print(f"Loop: {'ON' if self.loop_enabled else 'OFF'}")
        print("-" * 80)
        
        current = self.head
        position = 0
        
        while current:
            current_marker = " ► " if current == self.current else "   "
            duration_str = current.song.format_duration()
            
            if show_position:
                print(f"{position + 1:2d}.{current_marker}{current.song.title[:30]:<30} - {current.song.artist[:20]:<20} [{duration_str}]")
            else:
                print(f"{current_marker}{current.song.title[:30]:<30} - {current.song.artist[:20]:<20} [{duration_str}]")
            
            current = current.next
            position += 1
        
        print("-" * 80)
    
    def is_empty(self):
        """Check if playlist is empty"""
        return self.size == 0
    
    def clear_playlist(self):
        """Clear all songs from playlist"""
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
    
    def to_list(self):
        """Convert playlist to list of songs"""
        songs = []
        current = self.head
        while current:
            songs.append(current.song)
            current = current.next
        return songs



class MusicPlayer:
    """Enhanced music player with all data structures"""
    
    def __init__(self):
        self.current_playlist = None
        self.play_queue = PlayQueue()
        self.party_queue = PartyQueue()
        self.history = ListeningHistory()
        self.party_mode = False
        self.is_playing = False
        self.current_song = None
        self.playlists = {}
    
    def load_playlist(self, playlist):
        """Load a playlist for playback"""
        self.current_playlist = playlist
        if playlist and not playlist.is_empty():
            self.current_song = playlist.get_current_song()
    
    def create_playlist(self, name):
        """Create a new playlist"""
        if name in self.playlists:
            return False, "Playlist already exists"
        
        self.playlists[name] = LinkedPlaylist(name)
        return True, f"Playlist '{name}' created successfully"
    
    def get_playlist(self, name):
        """Get playlist by name"""
        return self.playlists.get(name)
    
    def delete_playlist(self, name):
        """Delete a playlist"""
        if name in self.playlists:
            if self.current_playlist == self.playlists[name]:
                self.current_playlist = None
                self.current_song = None
                self.is_playing = False
            del self.playlists[name]
            return True
        return False
    
    def play_next_song(self):
        """Get next song based on priority: play_queue -> party_queue -> playlist"""
        next_song = None
        
        if not self.play_queue.is_empty():
            next_song = self.play_queue.get_next_song()
        
        elif self.party_mode and not self.party_queue.is_empty():
            next_song = self.party_queue.get_next_song()
        
        elif self.current_playlist:
            next_song = self.current_playlist.next_song()
        
        if next_song:
            if self.current_song:
                self.history.add_to_history(self.current_song)
            
            self.current_song = next_song
            self.is_playing = True
            return next_song
        
        self.is_playing = False
        return None
    
    def play_previous_song(self):
        """Play previous song from playlist"""
        if self.current_playlist:
            prev_song = self.current_playlist.previous_song()
            if prev_song:
                if self.current_song:
                    self.history.add_to_history(self.current_song)
                self.current_song = prev_song
                self.is_playing = True
                return prev_song
        return None
    
    def add_to_play_next(self, song):
        """Add song to immediate play queue"""
        self.play_queue.add_to_queue(song)
    
    def enable_party_mode(self, enable=True):
        """Enable or disable party mode"""
        self.party_mode = enable
        if not enable:
            self.party_queue.clear_queue()
    
    def add_to_party_queue(self, song, votes=1):
        """Add song to party queue with votes"""
        self.party_queue.add_song(song, votes)
    
    def vote_for_song(self, song, votes=1):
        """Vote for a song in party mode"""
        return self.party_queue.vote_for_song(song, votes)
    
    def play_last_song_again(self):
        """Play the last song from history"""
        last_song = self.history.get_last_played()
        if last_song:
            if self.current_song:
                self.history.add_to_history(self.current_song)
            self.current_song = last_song
            self.is_playing = True
            return last_song
        return None
    
    def pause_playback(self):
        """Pause current playback"""
        self.is_playing = False
    
    def resume_playback(self):
        """Resume current playback"""
        if self.current_song:
            self.is_playing = True
            return self.current_song
        return None
    
    def stop_playback(self):
        """Stop playback and clear current song"""
        self.is_playing = False
        if self.current_song:
            self.history.add_to_history(self.current_song)
            self.current_song = None
    
    def get_current_status(self):
        """Get current player status"""
        return {
            'is_playing': self.is_playing,
            'current_song': self.current_song,
            'party_mode': self.party_mode,
            'current_playlist': self.current_playlist.name if self.current_playlist else None,
            'play_queue_size': self.play_queue.size(),
            'party_queue_size': self.party_queue.size(),
            'history_size': len(self.history.history)
        }
    
    def display_now_playing(self):
        """Display current playing information"""
        print("\n" + "="*60)
        print("NOW PLAYING")
        print("="*60)
        
        if self.current_song:
            print(f"♪ {self.current_song}")
            print(f"Status: {'Playing' if self.is_playing else 'Paused'}")
        else:
            print("No song currently selected")
        
        if self.current_playlist:
            print(f"Playlist: {self.current_playlist.name}")
        
        if self.party_mode:
            print("🎉 PARTY MODE ACTIVE")
        
        if not self.play_queue.is_empty():
            print(f"Play Next Queue: {self.play_queue.size()} songs")
        
        if self.party_mode and not self.party_queue.is_empty():
            print(f"Party Queue: {self.party_queue.size()} songs")
        
        print("="*60)
    
    def display_all_queues(self):
        """Display all queue contents"""
        print("\n=== QUEUE STATUS ===")
        
        # Play Next Queue
        play_queue_songs = self.play_queue.view_queue()
        if play_queue_songs:
            print("\nPlay Next Queue:")
            for i, song in enumerate(play_queue_songs, 1):
                print(f"  {i}. {song.title} - {song.artist}")
        else:
            print("\nPlay Next Queue: Empty")
        
        # Party Queue
        if self.party_mode:
            party_songs = self.party_queue.view_party_queue()
            if party_songs:
                print("\nParty Queue (with votes):")
                for i, (song, votes) in enumerate(party_songs, 1):
                    print(f"  {i}. {song.title} - {song.artist} ({votes} votes)")
            else:
                print("\nParty Queue: Empty")
        
        # Listening History
        recent_history = self.history.view_history(5)
        if recent_history:
            print("\nRecent Listening History:")
            for i, song in enumerate(recent_history, 1):
                print(f"  {i}. {song.title} - {song.artist}")
        else:
            print("\nListening History: Empty")
    
    def clear_all_queues(self):
        """Clear all queues and history"""
        self.play_queue.clear_queue()
        self.party_queue.clear_queue()
        self.history.clear_history()
    
    def get_playlist_names(self):
        """Get list of all playlist names"""
        return list(self.playlists.keys())
    
    def get_total_songs_in_playlists(self):
        """Get total number of songs across all playlists"""
        return sum(playlist.size for playlist in self.playlists.values())