# ES4 website

A website that showcases and advertises the games made by the ES4 game studio, built with Django.

Visitors can browse the games, read about each one and follow the studio's news. To download a game, they click the
link on its page, which takes them to an external website such as an app store. This site doesn't host or sell any
games itself.

It also has about and contact pages.

## Adding a download link

In the admin, open a game and fill in **Store url** with the address of the page where people can get it. The button
appears on the game's page once the link is saved. Games without a link show no button, and the sample games don't have
one. **Trailer url** works the same way for a video.

## Run it

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py seed_demo
.venv\Scripts\python manage.py createsuperuser
.venv\Scripts\python manage.py runserver
```

The site is at http://localhost:8000 and the admin is at http://localhost:8000/admin/.

`seed_demo` adds **invented** games and news. Replace or delete them before launch. Running it again leaves
existing entries alone, but puts back any that you deleted.

## Where things are

| To change | Go to |
| --- | --- |
| Games, news; read contact messages | The admin |
| Company name | `COMPANY_NAME` in `config/settings.py` |
| Home and About text, hero letters | `templates/pages/` |
| Colours, fonts, layout | `static/css/site.css` |
| Built-in game illustrations | `templates/art/` |

## Earlier design

`design-backup/bright/` holds the first, brightly coloured design. To restore it, run
`manage.py migrate games 0001`, delete migrations `0002` and `0003` in `games/migrations/`, then copy `templates/`,
`static/` and `models.py` (into `games/`) back, and change the colour names in `seed_demo.py` to match. Its
`db.sqlite3` is a copy of the data from before the change.

## Tests

```powershell
.venv\Scripts\python manage.py test
```

## Before going live

- Set `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY` and `DJANGO_ALLOWED_HOSTS` (comma separated).
- HTTPS is required when debug is off. If a proxy handles TLS, set `SECURE_PROXY_SSL_HEADER` to match it, or requests
  will redirect forever.
- Run `collectstatic`, and have the web server serve `staticfiles/` and `media/`.
- Move from SQLite to a database such as PostgreSQL if several servers will share it.
- Contact messages are only stored in the admin. No email is sent, and `check --deploy` reports `mail.E001` until you set a
  real email backend in `MAILERS`.
- Fonts load from Google Fonts. Host them yourself if your privacy policy needs it.
