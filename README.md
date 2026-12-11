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

- **Search page**: <http://localhost:8742/>. Search products by description and filter them by category and tags.
- **Admin**: <http://localhost:8742/admin/>, username `admin`, password `admin`. Categories, tags and products are managed there.

## Assumptions

- A product has one category and any number of tags.
- Search is a case-insensitive match on the product description only.
- Selecting several tags shows the products that have all of them.
- Search, category and tags combine: a product must match every one that is set.
- Results are paginated, 10 per page.

## AI usage
- I used AI to initialize the project, help write the Django templates, create the fixtures & generate this README.
- For tests, I designed the cases myself and used AI to generate the test data.
