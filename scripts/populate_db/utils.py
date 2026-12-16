from typing import Union
import urllib.request
import urllib.error


def imdb_id_to_str(imdb_id: Union[int, str]) -> str:
    """Return zero-padded string from `imdb_id`."""
    return f"{int(imdb_id):07d}"


def verify_url(url: str) -> bool:
    """
    Return True if `url` returns status code 200.

    If `url` cannot be opened or returns any other status code, return False.
    """

    try:
        resp = urllib.request.urlopen(url)
    except (urllib.error.HTTPError, urllib.error.URLError):
        return False
    else:
        return resp.status == 200
