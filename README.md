# monowhales.com

Static rebuild of the MONOWHALES Wix site, for GitHub Pages at www.monowhales.com.

- Edit content in `build.py` (releases, videos, contacts, socials) and styles in `css/site.css`.
- Run `python3 -I build.py` to regenerate `index.html`, `music/`, `contact/` and `404.html`.
- `404.html` sends old Wix paths (/tour, /manager, …) to the home page.
