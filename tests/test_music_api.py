from unittest.mock import patch
import pytest

from src.music_api import search_tracks, format_tracks

def test_format_tracks_empty():
    assert format_tracks([]) == []

def test_search_empty():
    with pytest.raises(ValueError):
        search_tracks("")

def test_search_invalid_limit():
    with pytest.raises(ValueError):
        search_tracks("indie", limit=11)

@patch("src.music_api.requests.get")
@patch("src.music_api.get_access_token")
    
def test_search_tracks(mock_token, mock_get):
    mock_token.return_value = "fake_token"
    
    mock_get.return_value.json.return_value = {
        "tracks": {
            "items": [
                {"name": "Example Song"}
            ]
        }
    }
    
    result = search_tracks("indie")
    
    assert len(result) == 1
    assert result[0]["name"] == "Example Song"
    
    mock_get.assert_called_once()
