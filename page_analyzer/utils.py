from urllib.parse import urlparse


def validate_address(url: str) -> str | None:
    if not url:
        return None

    stripped_url = url.strip()

    if stripped_url == '' or len(stripped_url) > 255:
        return None

    parse_url = urlparse(stripped_url)
    url_scheme = parse_url.scheme
    url_netloc = parse_url.netloc

    if url_scheme not in ("http", "https") or url_netloc == '':
        return None

    normalize_str = f'{url_scheme}://{url_netloc}'
    return normalize_str