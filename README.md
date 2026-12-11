# Product Catalog

Built with Django 6.1 and SQLite.

## Setup

Pick one of the two options. Each serves the app at <http://localhost:8742>.

### Option 1: Direct

Needs Python 3.12 or newer.

```sh
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata fixtures
python manage.py runserver 8742
```

### Option 2: devenv (Nix)

Needs [devenv](https://devenv.sh/getting-started/).

```sh
devenv up       # apply migrations, load the fixtures, then start the server
devenv shell    # or: a shell with Python and Django on the PATH
```

With [direnv](https://direnv.net), run `direnv allow` once and the environment loads whenever you enter the directory.

## Usage

- **Admin**: <http://localhost:8742/admin/>, username `admin`, password `admin`. Categories, tags and products are managed there.

## Assumptions

- A product has one category and any number of tags.
- The settings and the `admin` account are for local development only.

## AI usage

