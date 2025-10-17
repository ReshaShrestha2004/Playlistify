def save_songs_to_file(songs, filepath):
    """Save songs to simple text file"""
    try:
        with open(filepath, 'w', encoding='utf-8') as file:            
            for song in songs: 
                year_str = str(song.year) if song.year else ""
                line = f"{song.title}|{song.artist}|{song.album}|{song.duration}|{song.genre}|{year_str}\n"
                file.write(line)
        return True
    except Exception as e:
        print(f"Error saving to {filepath}: {e}")
        return False