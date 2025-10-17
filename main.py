from song import Song
from read import load_songs_from_file
from write import save_songs_to_file
from playlist import LinkedPlaylist, MusicPlayer
from utils import *

class MusicPlayerApp:
    def __init__(self):
        self.song_library = []
        self.player = MusicPlayer()
        self.current_playlist_name = None
        
        
    def load_library(self):
        self.song_library = load_songs_from_file("sample_songs.txt")
        print(f"Loaded {len(self.song_library)} songs")
        
    def display_songs(self, songs):
        for i, song in enumerate(songs, 1):
            print(f"{i}. {song}")

    def song_menu(self):
        print("\n1. View available songs")
        print("2. Filter songs")
        choice = input("Choose an option:")
        if choice == "1":
            print("\nAvailable songs:")
            self.display_songs(self.song_library)
            choice = input("\nPress Y/y if you want to sort songs:")
            if choice == "Y" or choice == "y":
                self.sort_menu()
            else:
                self.song_menu()
        elif choice == "2":
            self.filter_menu()
        else:
            print("Invalid input.")

    def sort_menu(self):
        print("\n=== Sort Songs ===")
        print("1. Sort by artist.")
        print("2. Sort by title.")
        print("3. Sort by duration.")
        choice = input("Choose option: ")
        if choice == "1":
            sorted = sort_songs_by_artist(self.song_library)
            print("\nSorted By Artist")
            print("*"*16)
            self.display_songs(sorted)
        if choice == "2":
            sorted = sort_songs_by_title(self.song_library)
            print("\nSorted By Title")
            print("*"*16)
            self.display_songs(sorted)
        if choice == "3":
            sorted = sort_songs_by_duration(self.song_library)
            print("\nSorted By Duration")
            print("*"*18)
            self.display_songs(sorted)
    
    def filter_menu(self):
        print("\n=== Filter Songs ===")
        print("1. Filter by artist.")
        print("2. Filter by genre.")
        print("3. Filter by year.")
        choice = input("Choose option: ")
        if choice == "1":
            artist = input("Enter artist name: ")
            filtered = filter_by_artist(self.song_library, artist)
            if filtered:
                print(f"\nSongs by {artist}:")
                self.display_songs(filtered)
            else:
                print("No songs found.")
        elif choice == "2":
            genre = input("Enter genre name: ")
            filtered = filter_by_genre(self.song_library, genre)
            if filtered:
                print(f"\nSongs of {genre} genre:")
                self.display_songs(filtered)
            else:
                print("No songs found.")
        elif choice == "3":
            year = input("Enter year: ")
            filtered = filter_by_year(self.song_library, year)
            if filtered:
                print(f"\nSongs of {genre}:")
                self.display_songs(filtered)
            else:
                print("No songs found.")
        else:
            print("Invalid input.")
    
    def playlist_menu(self):
        while True:
            print("\n=== Playlist Menu ===")
            print("1. Create new playlist")
            print("2. Select playlist")
            print("3. Add song to current playlist")
            print("4. Display current playlist")
            print("5. Remove song from playlist")
            print("6. Shuffle playlist (Week 2)")
            print("7. List all playlists")
            print("8. Back to main menu")
            
            choice = input("Choose option: ")
            
            if choice == "1":
                name = input("Enter playlist name: ")
                success, message = self.player.create_playlist(name)
                print(message)
                
            elif choice == "2":
                playlists = self.player.get_playlist_names()
                if playlists:
                    print("\nAvailable playlists:")
                    for i, name in enumerate(playlists, 1):
                        print(f"{i}. {name}")
                    try:
                        playlist_num = int(input("Enter playlist number: ")) - 1
                        if 0 <= playlist_num < len(playlists):
                            self.current_playlist_name = playlists[playlist_num]
                            playlist = self.player.get_playlist(self.current_playlist_name)
                            self.player.load_playlist(playlist)
                            print(f"Selected playlist: {self.current_playlist_name}")
                        else:
                            print("Invalid playlist number")
                    except ValueError:
                        print("Invalid input")
                else:
                    print("No playlists available")
                    
            elif choice == "3":
                if not self.current_playlist_name:
                    print("Please select a playlist first")
                    continue
                    
                if not self.song_library:
                    print("No songs available")
                    continue
                    
                print("\nAvailable songs:")
                self.display_songs(self.song_library)
                try:
                    song_num = int(input("Enter song number: ")) - 1
                    if 0 <= song_num < len(self.song_library):
                        playlist = self.player.get_playlist(self.current_playlist_name)
                        playlist.add_song(self.song_library[song_num])
                        print("Song added to playlist")
                    else:
                        print("Invalid song number")
                except ValueError:
                    print("Invalid input")
                    
            elif choice == "4":
                if self.current_playlist_name:
                    playlist = self.player.get_playlist(self.current_playlist_name)
                    playlist.display_playlist()
                else:
                    print("No playlist selected")
                    
            elif choice == "5":
                if not self.current_playlist_name:
                    print("No playlist selected")
                    continue
                    
                playlist = self.player.get_playlist(self.current_playlist_name)
                if playlist.is_empty():
                    print("Playlist is empty")
                    continue
                    
                playlist.display_playlist()
                try:
                    pos = int(input("Enter position to remove: ")) - 1
                    removed_song = playlist.remove_song(pos)
                    if removed_song:
                        print(f"Removed: {removed_song.title}")
                    else:
                        print("Invalid position")
                except ValueError:
                    print("Invalid input")
                    
            elif choice == "6":
                if not self.current_playlist_name:
                    print("No playlist selected")
                    continue
                    
                playlist = self.player.get_playlist(self.current_playlist_name)
                if playlist.size > 1:
                    songs = playlist.to_list()
                    shuffled = recursive_shuffle(songs.copy())
                    playlist.clear_playlist()
                    for song in shuffled:
                        playlist.add_song(song)
                    print("Playlist shuffled!")
                else:
                    print("Need at least 2 songs to shuffle")
                    
            elif choice == "7":
                playlists = self.player.get_playlist_names()
                if playlists:
                    print("\nAll playlists:")
                    for i, name in enumerate(playlists, 1):
                        playlist = self.player.get_playlist(name)
                        print(f"{i}. {name} ({playlist.size} songs)")
                else:
                    print("No playlists created")
                    
            elif choice == "8":
                break
            else:
                print("Invalid choice")
    
    def playback_menu(self):
        while True:
            print("\n=== Playback Controls ===")
            self.player.display_now_playing()
            
            print("1. Play/Resume")
            print("2. Pause")
            print("3. Next song")
            print("4. Previous song")
            print("5. Stop")
            print("6. Select song from playlist")
            print("7. View listening history")
            print("8. Back to main menu")
            
            choice = input("Choose option: ")
            
            if choice == "1":
                if self.player.current_song:
                    song = self.player.resume_playback()
                    if song:
                        print(f"Resumed: {song.title}")
                else:
                    if self.player.current_playlist:
                        song = self.player.play_next_song()
                        if song:
                            print(f"Now playing: {song.title}")
                        else:
                            print("No songs to play")
                    else:
                        print("No playlist loaded")
                        
            elif choice == "2":
                self.player.pause_playback()
                print("Playback paused")
                
            elif choice == "3":
                song = self.player.play_next_song()
                if song:
                    print(f"Now playing: {song.title}")
                else:
                    print("No next song available")
                    
            elif choice == "4":
                song = self.player.play_previous_song()
                if song:
                    print(f"Now playing: {song.title}")
                else:
                    print("No previous song available")
                    
            elif choice == "5":
                self.player.stop_playback()
                print("Playback stopped")
                
            elif choice == "6":
                if not self.player.current_playlist:
                    print("No playlist loaded")
                    continue
                    
                self.player.current_playlist.display_playlist()
                if not self.player.current_playlist.is_empty():
                    try:
                        pos = int(input("Enter song position to play: ")) - 1
                        song = self.player.current_playlist.move_to_position(pos)
                        if song:
                            self.player.current_song = song
                            self.player.is_playing = True
                            print(f"Now playing: {song.title}")
                        else:
                            print("Invalid position")
                    except ValueError:
                        print("Invalid input")
                        
            elif choice == "7":
                history = self.player.history.view_history(10)
                if history:
                    print("\nListening history:")
                    self.display_songs(history)
                else:
                    print("No listening history")
                    
            elif choice == "8":
                break
            else:
                print("Invalid choice")
    
    def queue_menu(self):
        while True:
            print("\n=== Queue Management ===")
            print(f"Play Next Queue: {self.player.play_queue.size()} songs")
            
            print("1. Add song to play next queue")
            print("2. View play next queue")
            print("3. Clear play next queue")
            print("4. Back to main menu")
            
            choice = input("Choose option: ")
            
            if choice == "1":
                if not self.song_library:
                    print("No songs available")
                    continue
                print("\nAvailable songs:")
                self.display_songs(self.song_library)
                try:
                    song_num = int(input("Enter song number: ")) - 1
                    if 0 <= song_num < len(self.song_library):
                        self.player.add_to_play_next(self.song_library[song_num])
                        print("Song added to play next queue")
                    else:
                        print("Invalid song number")
                except ValueError:
                    print("Invalid input")
                    
            elif choice == "2":
                queue_songs = self.player.play_queue.view_queue()
                if queue_songs:
                    print("\nPlay Next Queue:")
                    self.display_songs(queue_songs)
                else:
                    print("Play next queue is empty")
                    
            elif choice == "3":
                self.player.play_queue.clear_queue()
                print("Play next queue cleared")
                
            elif choice == "4":
                break
            else:
                print("Invalid choice")
    
    def party_menu(self):
        while True:
            print("\n=== Party Mode ===")
            print(f"Party Mode: {'ON' if self.player.party_mode else 'OFF'}")
            print(f"Party Queue: {self.player.party_queue.size()} songs")
            
            print("1. Toggle party mode")
            print("2. Add song to party queue")
            print("3. Vote for song")
            print("4. View party queue")
            print("5. Clear party queue")
            print("6. Back to main menu")
            
            choice = input("Choose option: ")
            
            if choice == "1":
                self.player.enable_party_mode(not self.player.party_mode)
                print(f"Party mode {'ON' if self.player.party_mode else 'OFF'}")
                
            elif choice == "2":
                if not self.song_library:
                    print("No songs available")
                    continue
                print("\nAvailable songs:")
                self.display_songs(self.song_library)
                try:
                    song_num = int(input("Enter song number: ")) - 1
                    if 0 <= song_num < len(self.song_library):
                        votes = int(input("Enter initial votes (default 1): ") or "1")
                        self.player.add_to_party_queue(self.song_library[song_num], votes)
                        print("Song added to party queue")
                    else:
                        print("Invalid song number")
                except ValueError:
                    print("Invalid input")
                    
            elif choice == "3":
                queue_info = self.player.party_queue.view_party_queue()
                if queue_info:
                    print("\nParty Queue:")
                    for i, (song, votes) in enumerate(queue_info, 1):
                        print(f"{i}. {song.title} - {votes} votes")
                    try:
                        song_num = int(input("Enter song number to vote for: ")) - 1
                        if 0 <= song_num < len(queue_info):
                            additional_votes = int(input("Enter additional votes: "))
                            song = queue_info[song_num][0]
                            if self.player.vote_for_song(song, additional_votes):
                                print("Votes added")
                            else:
                                print("Error adding votes")
                        else:
                            print("Invalid song number")
                    except ValueError:
                        print("Invalid input")
                else:
                    print("Party queue is empty")
                    
            elif choice == "4":
                queue_info = self.player.party_queue.view_party_queue()
                if queue_info:
                    print("\nParty Queue (sorted by votes):")
                    for i, (song, votes) in enumerate(queue_info, 1):
                        print(f"{i}. {song.title} by {song.artist} - {votes} votes")
                else:
                    print("Party queue is empty")
                    
            elif choice == "5":
                self.player.party_queue.clear_queue()
                print("Party queue cleared")
                
            elif choice == "6":
                break
            else:
                print("Invalid choice")
    
    def run(self):
        print("Music Playlist Manager")
        self.load_library()
        
        while True:
            print("\n=== MAIN MENU ===")
            print("1. Songs management")
            print("2. Playlist management")
            print("3. Playback controls")
            print("4. Play queue management")
            print("5. Party mode")
            print("6. Exit")
            
            choice = input("Choose option: ")
            
            if choice == "1":
                self.song_menu()
            elif choice == "2":
                self.playlist_menu()
            elif choice == "3":
                self.playback_menu()
            elif choice == "4":
                self.queue_menu()
            elif choice == "5":
                self.party_menu()
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice")


if __name__ == "__main__":
    app = MusicPlayerApp()
    app.run()