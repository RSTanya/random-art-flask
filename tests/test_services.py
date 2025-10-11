from unittest.mock import MagicMock

import pytest
import requests

from services.art_api import get_art


@pytest.fixture
def fake_requests(monkeypatch):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "pagination": {"total_pages": 1},
        "data": [
            {
                "image_id": 1,
                "title": "Mona Lisa",
                "artist_titles": ["Leonardo di ser Piero da Vinci"],
                "date_display": "1503—1519"}

        ]}
    monkeypatch.setattr("services.art_api.requests.get", MagicMock(return_value=mock_response))

    return mock_response


def test_get_art(fake_requests):

    art = get_art()
    assert art == {
        'title': "Mona Lisa",
        'artist_titles': "Leonardo di ser Piero da Vinci",
        'date_display': "1503—1519",
        'image_url': "https://www.artic.edu/iiif/2/1/full/843,/0/default.jpg"
    }


@pytest.fixture
def mock_api_fail(monkeypatch):
    def raise_error(*args, **kwargs):
        raise requests.RequestException("API not available")

    monkeypatch.setattr("services.art_api.requests.get", raise_error)


def test_api_fail(mock_api_fail):
    art = get_art()
    assert art == {
        'title': 'Error: API not available',
        'artist_titles': '',
        'date_display': '',
        'image_url': None
    }


@pytest.fixture
def mock_invalid_data(monkeypatch):
    def raise_error(*args, **kwargs):
        raise IndexError

    monkeypatch.setattr("services.art_api.requests.get", raise_error)


def test_invalid_data(mock_invalid_data):
    art = get_art()
    assert art == {
        'title': 'Error: Invalid data',
        'artist_titles': '',
        'date_display': '',
        'image_url': None
    }
