#!/usr/bin/env python3
"""Builds the MONOWHALES site: index.html, music/, contact/ and 404.html.

Edit the content below, then run:  python3 -I build.py
Every page shares one header and footer. Pages use relative links, so the same
files work at www.monowhales.com and in a test sub-folder (e.g. hqrecords.io/mwtest1).
"""
import hashlib
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://www.monowhales.com"
# Changes whenever site.css does, so browsers never keep a stale copy.
CSS_V = hashlib.sha1((ROOT / "css/site.css").read_bytes()).hexdigest()[:8]

# ---------------------------------------------------------------- content
SOCIAL = [
    ("Spotify", "i-sp", "https://open.spotify.com/artist/6Ok8AIUj7YYGC981xWCbgQ"),
    ("YouTube", "i-yt", "https://www.youtube.com/monowhales"),
    ("Apple Music", "i-am", "https://music.apple.com/ca/artist/monowhales/1284885840"),
    ("Instagram", "i-ig", "https://www.instagram.com/monowhales/"),
    ("TikTok", "i-tt", "https://www.tiktok.com/@monowhales"),
    ("Facebook", "i-fb", "https://www.facebook.com/MONOWHALES/"),
    ("X", "i-x", "https://x.com/monowhales"),
]

# Every release links straight to Spotify, Apple Music and (where there is an
# official video) YouTube. The old fanlink.to links are dead.
SP = "https://open.spotify.com/"
AM = "https://music.apple.com/ca/album/"
YT = "https://www.youtube.com/watch?v="

FEATURE = {
    "title": "Hear Me Out",
    "cover": "img/covers/hear-me-out.jpg",
    "link": SP + "track/0ODCczmWzeAEGCDuzmL1lY",
    "platforms": [
        ("Spotify", "i-sp", SP + "track/0ODCczmWzeAEGCDuzmL1lY"),
        ("Apple Music", "i-am", AM + "hear-me-out-single/6772345518"),
        ("YouTube", "i-yt", YT + "qGhtXGpsY2s"),
    ],
}

# (title, cover file, spotify, apple music, youtube video id or None)
SINGLES = [
    ("RICH$$$", "rich", SP + "track/3i7W019bB3OuAlbK1ae0iP", AM + "tunnel-vision/6766975709?i=6766975718", "RNCwt-GADz8"),
    ("CTRL^^^", "ctrl", SP + "track/5cpFZxFm6Ol88gbUIFDEeX", AM + "tunnel-vision/6766975709?i=6766975710", "IQzDUl0y8j8"),
    ("New Threads", "new-threads", SP + "track/5fUIZeQjBzlidfMFKNQl1o", AM + "tunnel-vision/6766975709?i=6766975717", "Ye35vm-Di9E"),
    ("Song 2", "song-2", SP + "album/5cJThR0EMaflCfc3JMLsfJ", AM + "song-2-single/6772349571", None),
    ("RWLYD", "rwlyd", SP + "album/6cwAN4Xn2AikIwWTaWzUci", AM + "rwlyd-really-wanna-let-you-down-single/6772297892", "puDmlMsmjk0"),
    ("The Hand That Feeds", "the-hand-that-feeds", SP + "album/3aPdBdsfnO8R0HKyO3cDhV", AM + "the-hand-that-feeds-single/6772349538", None),
    ("Out With The Old", "out-with-the-old", SP + "album/00eougz5jklcyMymrNwwlO", AM + "out-with-the-old-single/6772343352", None),
    ("Real Love", "real-love", SP + "album/1nLsL2i1eT0q6R6ArkcX3L", AM + "real-love-single/6772300079", "QPQKJBer1Z0"),
    ("Take It Back", "take-it-back", SP + "album/0CFRwX4CtHrj2H5Xinsszg", AM + "take-it-back-single/6769673490", "NVNwxK1Ej6M"),
]

ALBUMS = [
    ("Tunnel Vision", "tunnel-vision", SP + "album/7oTix5VgBJmTcUgsPRip82", AM + "tunnel-vision/6766975709", None),
    ("Daytona Bleach", "daytona-bleach", SP + "album/28NUgP0IcUp3ePuD1Nm3U1", AM + "daytona-bleach/6769673793", None),
    ("Control Freak", "control-freak", SP + "album/27PXmXk2mfk4Vvy1meviDu", AM + "control-freak-ep/6769671779", None),
]

MAIN_VIDEO = ("qGhtXGpsY2s", "Hear Me Out [Official Video]")
VIDEOS = [
    ("i4DnNQEEi_U", "All or Nothing [Official Video]"),
    ("puDmlMsmjk0", "RWLYD (Really Wanna Let You Down) [Official Video]"),
    ("QPQKJBer1Z0", "Real Love [Official Video]"),
    ("NVNwxK1Ej6M", "Take It Back [Official Video]"),
    ("vQbZIHuAJpQ", "Let It Go [Official Video]"),
    ("eRAxKIsPrdM", "He Said/She Said (I Wait) [Official Video]"),
    ("IQzDUl0y8j8", "CTRL^^^ [Official Video]"),
    ("Ye35vm-Di9E", "New Threads [Official Video]"),
    ("Qbtzeg54zzs", "StuckintheMiddle [Official Video]"),
    ("RNCwt-GADz8", "RICH$$$ [Official Music Video]"),
    ("7pIxXA7UwUo", "Change### [Official Music Video]"),
]

CONTACTS = [
    ("Management", "Enlightened Management", "info@enlightenedmanagement.com"),
    ("Publishing", "Vince Degiorgio", "vince@cymbamusic.com"),
]

# ---------------------------------------------------------------- icons
EXTRA_ICONS = """
  <symbol id="i-fb" viewBox="0 0 24 24"><path d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/></symbol>
  <symbol id="i-x" viewBox="0 0 24 24"><path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></symbol>
"""
ICONS = (ROOT / "_icons_src.svg").read_text().replace("</svg>", EXTRA_ICONS + "</svg>")


# ---------------------------------------------------------------- templates
def e(s):
    return escape(s, quote=True)


def head(title, desc, path, p):
    url = SITE + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#2f2e2e">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MONOWHALES">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{p}img/favicon.png">
<link rel="apple-touch-icon" href="{p}img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Special+Elite&display=swap">
<link rel="stylesheet" href="{p}css/site.css?v={CSS_V}">
</head>
<body>
{ICONS}"""


def header(p, current):
    soc = "\n".join(
        f'    <a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}"><svg><use href="#{i}"/></svg></a>'
        for n, i, u in SOCIAL)
    nav = "\n".join(
        f'    <a href="{p}{slug}/"{" aria-current=page" if slug == current else ""}>{slug}</a>'
        for slug in ("music", "contact"))
    return f"""<header class="site-head">
  <div class="wrap">
  <a class="logo" href="{p or './'}"><img src="{p}img/logo-white.png" alt="MONOWHALES" width="1306" height="220"></a>
  <nav class="social" aria-label="MONOWHALES elsewhere">
{soc}
  </nav>
  <nav class="nav" aria-label="Site">
{nav}
  </nav>
  </div>
</header>
"""


def footer(p):
    return f"""<footer class="site-foot">
  <div class="wrap">
    <img class="factor" src="{p}img/factor-canada.png" alt="FACTOR and the Government of Canada" width="900" height="127">
    <small>&copy; MONOWHALES</small>
    <img class="mark" src="{p}img/mark-red.png" alt="" width="1014" height="668">
  </div>
</footer>
<script>
function closeMenus(except) {{
  document.querySelectorAll('.rel.open').forEach(function (r) {{
    if (r !== except) {{ r.classList.remove('open'); r.firstElementChild.setAttribute('aria-expanded', 'false'); }}
  }});
}}
document.addEventListener('click', function (ev) {{
  /* Release covers: tap to open the listen menu, tap elsewhere to close. */
  var c = ev.target.closest('.rel-cover');
  closeMenus(c && c.parentNode);
  if (c) {{
    var open = c.parentNode.classList.toggle('open');
    c.setAttribute('aria-expanded', open);
    return;
  }}
  /* Video thumbnails: swap in the YouTube player. Only one plays at a time:
     starting another puts the previous one back to its thumbnail. */
  var b = ev.target.closest('button.yt');
  if (!b) return;
  document.querySelectorAll('.yt-player').forEach(function (old) {{ old.replaceWith(old._thumb); }});
  var f = document.createElement('iframe');
  f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.id + '?autoplay=1&rel=0';
  f.title = b.getAttribute('aria-label').replace(/^Play /, '');
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  /* Replace the whole button: a player inside a <button> never gets clicks. */
  var box = document.createElement('div');
  box.className = 'yt-player';
  box._thumb = b;
  box.appendChild(f);
  b.replaceWith(box);
}});
/* Keyboard: Escape closes a listen menu; so does tabbing out of it. */
document.addEventListener('keydown', function (ev) {{
  if (ev.key !== 'Escape') return;
  var r = document.querySelector('.rel.open') || (document.activeElement && document.activeElement.closest('.rel'));
  closeMenus();
  if (r) r.firstElementChild.focus();
}});
document.addEventListener('focusout', function (ev) {{
  var r = ev.target.closest && ev.target.closest('.rel.open');
  if (r && !(ev.relatedTarget && r.contains(ev.relatedTarget))) closeMenus();
}});
</script>
</body>
</html>
"""


def platforms(p):
    return "\n".join(
        f'      <a href="{u}" target="_blank" rel="noopener"><svg><use href="#{i}"/></svg>{n}</a>'
        for n, i, u in FEATURE["platforms"])


def yt(vid, title, big=False):
    q = "maxresdefault" if big else "hqdefault"
    return (f'<button class="yt" type="button" data-id="{vid}" aria-label="Play {e(title)}" '
            f'style="background-image:url(https://i.ytimg.com/vi/{vid}/{q}.jpg)"><span class="play"></span></button>')


def release_grid(items, p):
    # Cover = button. Hover (mouse) or tap (touch) reveals the listen menu over the art.
    out = []
    for name, slug, sp, am, vid in items:
        links = [("Spotify", "i-sp", sp), ("Apple Music", "i-am", am)]
        if vid:
            links.append(("YouTube", "i-yt", YT + vid))
        menu = "".join(
            f'<a href="{u}" target="_blank" rel="noopener"><svg><use href="#{i}"/></svg>{n}</a>'
            for n, i, u in links)
        out.append(
            f'    <div class="rel">\n'
            f'      <button class="rel-cover" type="button" aria-expanded="false" aria-label="Listen to {e(name)}">'
            f'<img src="{p}img/covers/{slug}.jpg" alt="{e(name)} cover art" loading="lazy" width="700" height="700"></button>\n'
            f'      <div class="rel-menu" role="group" aria-label="Listen to {e(name)}">{menu}</div>\n'
            f'      <span>{e(name)}</span>\n'
            f'    </div>')
    return "\n".join(out)


# ---------------------------------------------------------------- pages
def home():
    p = ""
    f = FEATURE
    photos = [("drummer", "MONOWHALES"), ("singer", "MONOWHALES"), ("guitarist", "MONOWHALES")]
    figs = "\n".join(f'  <figure><img src="img/photos/{n}.jpg" alt="{a}" width="933" height="1400"></figure>'
                     for n, a in photos)
    return (head("MONOWHALES", "MONOWHALES: music, videos and contact.", "/", p)
            + header(p, "") + f"""<main class="hero">
{figs}
  <section class="feature" aria-labelledby="ft">
    <img class="cover" src="{f['cover']}" alt="{f['title']} cover art" width="1000" height="1000">
    <div>
      <p class="eyebrow">Latest release</p>
      <h2 id="ft">{f['title']}</h2>
    </div>
    <a class="btn" href="{f['link']}" target="_blank" rel="noopener">listen now</a>
  </section>
</main>
""" + footer(p))


def music():
    p = "../"
    f = FEATURE
    vids = "\n".join(f'    <div class="vid">{yt(v, t)}<p>MONOWHALES &ndash; {e(t)}</p></div>' for v, t in VIDEOS)
    return (head("Music | MONOWHALES", "Stream MONOWHALES singles and albums, and watch the official videos.", "/music/", p)
            + header(p, "music") + f"""<main class="page">
<div class="wrap">
  <h1 class="title">PLAY MONOWHALES MUSIC</h1>

  <section class="spotlight" aria-labelledby="ft">
    <a href="{f['link']}" target="_blank" rel="noopener"><img src="{p}{f['cover']}" alt="{f['title']} cover art" width="1000" height="1000"></a>
    <div>
      <p class="eyebrow">Latest release</p>
      <h2 id="ft">{f['title'].upper()}</h2>
      <a class="btn solid" href="{f['link']}" target="_blank" rel="noopener">listen now</a>
      <div class="platforms">
{platforms(p)}
      </div>
    </div>
  </section>

  <h2 class="subtitle">SINGLES</h2>
  <div class="grid covers">
{release_grid(SINGLES, p)}
  </div>

  <h2 class="subtitle">PLAY MONOWHALES ALBUMS</h2>
  <div class="grid covers">
{release_grid(ALBUMS, p)}
  </div>

  <h2 class="subtitle">WATCH MONOWHALES VIDEOS</h2>
  <div class="video-main vid">{yt(*MAIN_VIDEO, big=True)}<p>MONOWHALES &ndash; {e(MAIN_VIDEO[1])}</p></div>
  <div class="grid">
{vids}
  </div>
</div>
</main>
""" + footer(p))


def contact():
    p = "../"
    cards = "\n".join(f"""  <section>
    <h2>{role}</h2>
    <p>{e(name)}</p>
    <p><a href="mailto:{mail}">{mail}</a></p>
    <a class="btn" href="mailto:{mail}">contact</a>
  </section>""" for role, name, mail in CONTACTS)
    return (head("Contact | MONOWHALES", "Management and publishing contacts for MONOWHALES.", "/contact/", p)
            + header(p, "contact") + f"""<main class="page">
<div class="wrap">
  <h1 class="title">CONTACT MONOWHALES</h1>
  <div class="contacts">
{cards}
  </div>
</div>
</main>
""" + footer(p))


def not_found():
    # GitHub Pages serves this for any missing path (old /tour, /manager, …),
    # so links here are root-based rather than relative.
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>MONOWHALES</title><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=/">
<link rel="icon" type="image/png" href="/img/favicon.png">
<style>body{{margin:0;background:#273441;color:#f4f1ea;font:16px "Courier New",monospace;display:grid;place-items:center;min-height:100vh}}a{{color:#ff3d00}}</style>
</head><body><p>This page has moved. <a href="/">Go to monowhales.com</a></p></body></html>
"""


def main():
    out = {
        "index.html": home(),
        "music/index.html": music(),
        "contact/index.html": contact(),
        "404.html": not_found(),
    }
    for rel, html in out.items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html)
        print("wrote", rel, len(html), "bytes")


if __name__ == "__main__":
    main()
