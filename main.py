import requests

from src.music_api import (search_tracks, format_tracks)

def main():
    print("=" * 40)
    print("MOODIFY - Music Discovery")
    print("Music catalog powered by Spotify")
    print("=" * 40)

    query = input("\nSearch for music: ").strip()
    if not query:
        print("Please enter a search term.")
        return

    try:
        tracks = search_tracks(query)
        songs = format_tracks(tracks)
        
        if not songs:
            print("\nNo songs found for your search.")
            return
        
        print("\nSearch Results:")
        
        for index, song in enumerate(songs, start=1):
            print(f"{index}. {song['title']}")
            print(f"   Artist: {song['artist']}")
            print(f"   Album: {song['album']}")
            print(f"   Spotify: {song['spotify_url']}")
            print()
    
    except requests.exceptions.HTTPError as error:
        status = error.response.status_code
        
        print(f"\nSpotify API request failed with status code {status}.")
    
    except requests.exceptions.RequestException:
        print(f"\nConfiguration or input error: {error}")

if __name__ == "__main__":
    main()