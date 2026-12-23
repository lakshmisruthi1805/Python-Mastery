my_songs = input().split(',')
friend_songs = input().split(',')
target_song = input().strip()
my_songs = [song.strip() for song in my_songs]
friend_songs = [song.strip() for song in friend_songs]
playlist = my_songs + friend_songs
playlist.sort()
play_count = playlist.count(target_song)
print(f"Playlist: {playlist}")
print(f"Times played: {play_count}")