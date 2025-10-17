from song import Song

def load_songs_from_file(filepath):
    """Load songs from simple text file and convert to Song objects"""
    try:
        songs = []
        with open(filepath, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, 1):
                line = line.strip()
                if not line or line.startswith('#'):  
                    continue
                
                try:
                    parts = line.split('|')
                    if len(parts) >= 5:
                        title = parts[0].strip()
                        artist = parts[1].strip()
                        album = parts[2].strip()
                        duration = int(parts[3].strip())
                        genre = parts[4].strip()
                        year = int(parts[5].strip()) if len(parts) > 5 and parts[5].strip() else None
                        
                        song = Song(title, artist, album, duration, genre, year)
                        songs.append(song)
                    else:
                        print(f"Warning: Invalid format on line {line_num}: {line}")
                        
                except ValueError as e:
                    print(f"Warning: Error parsing line {line_num}: {e}")
                    continue
                    
        return songs
        
    except FileNotFoundError:
        print(f"File {filepath} not found. Creating empty song library.")
        return []
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return []