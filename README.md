# Moodify

An intelligent music recommendation system based on mood,
genre, and artist preferences.

## About the Project

Moodify is a Python-based music recommendation system
designed to evolve from a rule-based application into
a machine learning-powered web application.

## Features

- Music recommendations based on mood
- Genre-based filtering
- Artist-based recommendations
- Interactive web interface (planned)
- Personalized recommendations (planned)
- Machine learning integration (planned)

## Technologies

- Python
- Pandas
- Streamlit
- SQLite
- Scikit-learn
- Pytest
- Git and GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/RafaelaMMello/moodify.git
cd moodify
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the terminal application:

```bash
python main.py
```

Run the web application:

```bash
python -m streamlit run app.py
```

## Spotify API Integration

Moodify uses the Spotify Web API to search and display
music catalog information.

### Configuration

1. Create an application in the Spotify Developer Dashboard.
2. Obtain your Client ID and Client Secret.
3. Copy `.env.example` to `.env`.
4. Add your credentials to the `.env` file.

A Spotify Premium developer account is required.

### Current Features

- Spotify API authentication
- Automatic access token renewal before expiration
- Music catalog search
- Artist and genre search filters
- Music and album metadata display
- Spotify track links
- Basic error handling
- Automated unit tests

### Run the application

```bash
python main.py
```

### Run tests

```bash
python -m pytest tests/test_music_api.py -v
```

### Data Usage

Spotify catalog data is used for search and display only.
It is not used as input or training data for AI models.

## Project Status

Under development.

Current stage: Spotify API integration.

## License

This project is licensed under the MIT License.
