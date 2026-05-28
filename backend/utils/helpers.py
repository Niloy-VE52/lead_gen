import re
from urllib.parse import urlparse, parse_qs, unquote

STOP_WORDS = {
    "senior", "junior", "lead", "staff",
    "principal", "remote", "contract",
    "part", "full", "time", "at",
    "and", "or", "the"
}

def extract_real_url(redirect_url: str) -> str:
    if not redirect_url:
        return ""

    if "linkedin.com/redir/redirect" not in redirect_url:
        return redirect_url

    parsed = urlparse(redirect_url)
    params = parse_qs(parsed.query)
    real_url = params.get("url", [""])[0]

    return unquote(real_url)

def normalize(title):
    return re.sub(r'[^a-z0-9 ]', '', title.lower().strip())