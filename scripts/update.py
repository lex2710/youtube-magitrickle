from pathlib import Path
import re
from urllib.request import urlopen

root = Path(__file__).resolve().parents[1]
required = set(["ggpht.com","googlevideo.com","youtu.be","youtube-nocookie.com","youtube.com","youtube.googleapis.com","youtubeembeddedplayer.googleapis.com","youtubei.googleapis.com","yt3.googleusercontent.com","ytimg.com"])
allowed = set(["ggpht.com","googlevideo.com","youtu.be","youtube-nocookie.com","youtube.com","youtube.googleapis.com","youtubeembeddedplayer.googleapis.com","youtubei.googleapis.com","yt3.googleusercontent.com","ytimg.com","ggpht.cn","withyoutube.com","yt.be","youtubeeducation.com","youtubefanfest.com","youtubegaming.com","youtubekids.com","youtubemobilesupport.com","wide-youtube.l.google.com","youtube-ui.l.google.com"])
sources = {
    "v2fly": "https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/youtube",
    "MetaCubeX": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/youtube.list",
}

def parse(data, manual=False):
    result = set()
    for line in data.splitlines():
        parts = line.split("#", 1)[0].strip().lower().split()
        if not parts:
            continue
        domain = re.sub(r"^(full:|domain:|\+\.)", "", parts[0])
        if domain in allowed or re.fullmatch(r"(youtube|youtubego)\.(?:[a-z]{2}|com|cat|soy|(?:co|com)\.[a-z]{2})", domain):
            result.add(domain)
        elif manual:
            raise ValueError(f"Unexpected manual domain: {domain}")
        else:
            print(f"Skipped: {domain}")
    if not required.issubset(result) or not 10 <= len(result) <= 400:
        raise ValueError("Missing required domains or invalid count")
    return result

domains = parse((root / "domains.txt").read_text(), manual=True)
for name, url in sources.items():
    with urlopen(url, timeout=30) as response:
        raw = response.read(65537)
    if len(raw) > 65536:
        raise ValueError("Unexpected response size")
    entries = parse(raw.decode("utf-8"))
    if len(entries) < 100:
        raise ValueError(f"{name}: unexpectedly short list")
    domains.update(entries)
    print(f"{name}: {len(entries)} accepted domains")
if len(domains) > 400:
    raise ValueError("Combined list too large")
target = root / "YouTube.mtrickle"
tmp = target.with_suffix(".tmp")
tmp.write_text("\n".join(sorted(domains)) + "\n", encoding="utf-8")
tmp.replace(target)
print(f"Validated {len(domains)} domains")
