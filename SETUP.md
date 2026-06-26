# Little Lemon Capstone — Setup Guide

## 1. Clone & enter the project
```bash
git clone <your-repo-url>
cd LittleLemonCapstone
```

## 2. Create a virtual environment & install dependencies
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```
> `mysqlclient` needs MySQL's dev headers on your machine.
> - macOS: `brew install mysql-client pkg-config`
> - Ubuntu/Debian: `sudo apt install default-libmysqlclient-dev pkg-config python3-dev`
> - Windows: easiest via `pip install mysqlclient` after installing MySQL Connector/C, or use WSL.

## 3. Create the MySQL database
```sql
mysql -u root -p
CREATE DATABASE littlelemon_db;
```
Then update `USER` / `PASSWORD` in `LittleLemon/settings.py` under `DATABASES`
to match your local MySQL credentials.

## 4. Run migrations
```bash
python manage.py migrate
```

## 5. Create an admin user (optional, for Django admin)
```bash
python manage.py createsuperuser
```

## 6. Run the dev server
```bash
python manage.py runserver
```
Visit http://127.0.0.1:8000/ for the static home page.
Visit http://127.0.0.1:8000/admin/ for the Django admin.

## 7. Run unit tests
```bash
python manage.py test
```

## 8. Test the API
See `README.txt` for the full list of API paths to test with Insomnia
(or Postman). Remember: register a user, log in to get a token, then send
`Authorization: Token <token>` as a header on protected endpoints.
