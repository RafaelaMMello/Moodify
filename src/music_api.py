import time

import requests

from src.config import (
    SPOTIFY_CLIENT_ID,
    SPOTIFY_CLIENT_SECRET,
    SPOTIFY_TOKEN_URL,
    SPOTIFY_API_URL,
)

_access_token = None
_token_expires_at = 0

# getting an access token from Spotify API using client credentials flow
def get_access_token():
    global _access_token, _token_expires_at
    
    if _access_token and time.monotonic() < _token_expires_at:
        return _access_token
    
    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        raise ValueError(
            "Spotify credentials are missing."
            )
    
    response = requests.post(
        SPOTIFY_TOKEN_URL,
        auth=(SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET),
        data={"grant_type": "client_credentials"},
        timeout=15
    )
    
    response.raise_for_status()
    
    data = response.json()
    
    _access_token = data["access_token"]
    _token_expires_at = (time.monotonic() + data["expires_in"] - 60)
    
    return _access_token

# searching for tracks based on a query, limit, and market
def search_tracks(query, limit=10, market="BR"):
    if not query.strip():
        raise ValueError("Search query cannot be empty.")
    
    if not 1 <= limit <= 10:
        raise ValueError("Limit must be between 1 and 10.")
    
    token = get_access_token()
    
    headers = {"Authorization": f"Bearer {token}"}
    
    params = {
        "q": query,
        "type": "track",
        "limit": limit,
        "market": market,
    }
    
    response = requests.get(
        f"{SPOTIFY_API_URL}/search", headers=headers, params=params, timeout=15
        )
    response.raise_for_status()
    data = response.json()
    return data["tracks"]["items"]

# filtering and formatting the tracks to return only relevant information
def format_tracks(tracks):
    formatted_tracks = []
    
    for track in tracks:
        artists = ", ".join([artist["name"] for artist in track["artists"]])
        
        images = track["album"].get("images", [])
        
        formatted_tracks.append({
            "id": track["id"],
            "title": track["name"],
            "artist": artists,
            "album": track["album"]["name"],
            "release_date": track["album"]["release_date"],
            "duration_ms": track["duration_ms"],
            "spotify_url": track["external_urls"]["spotify"],
            "image_url": images[0]["url"] if images else None
        })
    
    return formatted_tracks