LITTLE LEMON CAPSTONE PROJECT - API PATHS FOR PEER REVIEW
===========================================================

Base URL (when running locally): http://127.0.0.1:8000

Before testing the API endpoints below, register a user and obtain an
auth token. Protected endpoints require this token to be sent in the
request header as:  Authorization: Token <your_token_here>

1. Home page (static HTML served by Django)
   GET  http://127.0.0.1:8000/

2. Register a new user
   POST http://127.0.0.1:8000/auth/users/
   Body (JSON): { "username": "testuser", "email": "test@example.com",
                  "password": "StrongPass123", "re_password": "StrongPass123" }

3. Obtain auth token (login)
   POST http://127.0.0.1:8000/auth/token/login/
   Body (JSON): { "username": "testuser", "password": "StrongPass123" }
   -> Response returns "auth_token". Use this for protected endpoints below.

4. Destroy auth token (logout)
   POST http://127.0.0.1:8000/auth/token/logout/
   Header: Authorization: Token <your_token_here>

5. List all menu items (no auth required)
   GET  http://127.0.0.1:8000/api/menu/

6. Add a new menu item (auth required)
   POST http://127.0.0.1:8000/api/menu/
   Header: Authorization: Token <your_token_here>
   Body (JSON): { "title": "Lemon Dessert", "price": "5.50", "featured": false }

7. Retrieve a single menu item (no auth required)
   GET  http://127.0.0.1:8000/api/menu/1/

8. Update a menu item (auth required)
   PUT  http://127.0.0.1:8000/api/menu/1/
   Header: Authorization: Token <your_token_here>
   Body (JSON): { "title": "Greek Salad", "price": "13.99", "featured": true }

9. Delete a menu item (auth required)
   DELETE http://127.0.0.1:8000/api/menu/1/
   Header: Authorization: Token <your_token_here>

10. List all table bookings (auth required)
    GET  http://127.0.0.1:8000/api/bookings/
    Header: Authorization: Token <your_token_here>

11. Create a new table booking (auth required)
    POST http://127.0.0.1:8000/api/bookings/
    Header: Authorization: Token <your_token_here>
    Body (JSON): { "name": "Ayan Khan", "no_of_guests": 4,
                   "booking_date": "2026-07-01T19:30:00Z" }

12. Update a table booking (auth required)
    PUT  http://127.0.0.1:8000/api/bookings/1/
    Header: Authorization: Token <your_token_here>

13. Delete a table booking (auth required)
    DELETE http://127.0.0.1:8000/api/bookings/1/
    Header: Authorization: Token <your_token_here>

NOTES FOR REVIEWERS
--------------------
- Run "python manage.py migrate" then "python manage.py runserver" before testing.
- A MySQL database is used (see settings.py); update the credentials there
  to match your local MySQL setup, or see SETUP.md for full steps.
- Unit tests can be run with: python manage.py test
