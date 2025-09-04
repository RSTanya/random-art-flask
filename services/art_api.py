import logging
import random

import requests

from config import Config


def get_art() -> dict[str, str | None]:
    """Возвращает случайное произведение искусства из Art Institute of Chicago."""

    try:
        response = requests.get(Config.API_URL, params={'limit': 1})
        response.raise_for_status()
        total_pages = response.json()['pagination']['total_pages']  # общее кол-во страниц

        # Случайная страница
        random_page = random.randint(1, total_pages)
        response = requests.get(Config.API_URL, params={'limit': 1, 'page': random_page})
        result = response.json()['data'][0]

        # Изображение
        image_url = None
        if result.get('image_id'):
            image_url = f"https://www.artic.edu/iiif/2/{result['image_id']}/full/843,/0/default.jpg"

        # Автор
        artist_titles = 'unknown'
        if result.get('artist_titles'):
            artist_titles = ', '.join(result['artist_titles'])

        logging.info(f"Artwork fetched: {result.get('title', 'unknown')} by {artist_titles}")

        art = {
            'title': result.get('title', 'unknown'),
            'artist_titles': artist_titles,
            'date_display': result.get('date_display', 'unknown'),
            'image_url': image_url
        }
    except requests.RequestException as e:
        logging.error(f"API request failed: {e}")
        art = {
            'title': 'Error: API not available',
            'artist_titles': '',
            'date_display': '',
            'image_url': None
        }

    except (KeyError, IndexError) as e:
        logging.error(f"Error parsing API data: {e}")
        art = {
            'title': 'Error: Invalid data',
            'artist_titles': '',
            'date_display': '',
            'image_url': None
        }

    return art
