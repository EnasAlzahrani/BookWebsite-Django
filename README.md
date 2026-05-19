# Book Review API

A RESTful API for a book review system built with Django REST Framework. Users can register, log in, browse books, post reviews, and manage their accounts using JWT authentication.

---

##  Tools & Libraries

- Python 3
- Django 4+
- Django REST Framework
- djangorestframework-simplejwt
- SQLite3 (default database)

---

##  How to Run the Project Locally

### 1. Clone the repository
```bash
git clone https://github.com/your-username/BookWebsite.git
cd BookWebsite
```

### 2. Install dependencies
```bash
pip install django djangorestframework djangorestframework-simplejwt
```

### 3. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create a superuser (admin)
```bash
python manage.py createsuperuser
```

### 5. Run the server
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000`

---

##  Authentication Mechanism

This project uses **JWT (JSON Web Token)** authentication via `djangorestframework-simplejwt`.

When a user logs in via `POST /api/token/`, the API returns two tokens:

- **Access token** — used to authenticate requests. Passed in the `Authorization` header as `Bearer <token>`. Expires after a short time (~5 minutes).
- **Refresh token** — used to get a new access token without logging in again. Send it to `POST /api/token/refresh/`.

This is more secure and scalable than basic token authentication because tokens are self-contained, expire automatically, and do not require database lookups on every request.

---

##  API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/register/` | Register a new user |
| POST | `/api/token/` | Login and obtain JWT |
| POST | `/api/token/refresh/` | Refresh access token |
| POST | `/api/change-password/` | Change user password |

### Book Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/books/` | List all books |
| GET | `/api/books/<id>/` | Retrieve book details |
| POST | `/api/books/` | Add a new book (Admin only) |
| PUT | `/api/books/<id>/` | Edit a book (Admin only) |
| DELETE | `/api/books/<id>/` | Delete a book (Admin only) |

### Review Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/books/<book_id>/reviews/` | Add a review to a book |
| GET | `/api/books/<book_id>/reviews/` | Get all reviews for a book |
| PUT | `/api/reviews/<id>/` | Edit a review (Owner only) |
| DELETE | `/api/reviews/<id>/` | Delete a review (Owner only) |

---

## How to Test Each Endpoint (Postman)

> For all endpoints that require authentication, add this to the **Headers** tab:
> `Authorization` : `Bearer your_access_token_here`

---

### 1. Register a New User
- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/register/`
- **Body (raw JSON):**
```json
{
    "username": "john",
    "email": "john@example.com",
    "password": "securepass123"
}
```
- **Expected:** `201 Created`
```json
{
    "message": "User registered successfully."
}
```

---

### 2. Login and Obtain JWT
- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/token/`
- **Body (raw JSON):**
```json
{
    "username": "john",
    "password": "securepass123"
}
```
- **Expected:** `200 OK`
```json
{
    "access": "eyJhbGciOiJIUzI1NiIs...",
    "refresh": "eyJhbGciOiJIUzI1NiIs..."
}
```

---

### 3. Refresh Access Token
- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/token/refresh/`
- **Body (raw JSON):**
```json
{
    "refresh": "your_refresh_token_here"
}
```
- **Expected:** `200 OK`
```json
{
    "access": "eyJhbGciOiJIUzI1NiIs..."
}
```

---

### 4. Change Password
- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/change-password/`
- **Headers:** `Authorization: Bearer your_access_token`
- **Body (raw JSON):**
```json
{
    "old_password": "securepass123",
    "new_password": "newpass456"
}
```
- **Expected:** `200 OK`
```json
{
    "message": "Password changed successfully."
}
```

---

### 5. Create a Book (Admin only)
- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/books/`
- **Headers:** `Authorization: Bearer your_admin_token`
- **Body (raw JSON):**
```json
{
    "title": "Tuesdays with Morrie",
    "author": "Mitch Albom",
    "description": "A memoir about life lessons shared between a man and his dying professor every Tuesday."
}
```
- **Expected:** `201 Created`
```json
{
    "id": 1,
    "title": "Tuesdays with Morrie",
    "author": "Mitch Albom",
    "description": "A memoir about life lessons shared between a man and his dying professor every Tuesday."
}
```

---

### 6. List All Books
- **Method:** GET
- **URL:** `http://127.0.0.1:8000/api/books/`
- **Expected:** `200 OK`
```json
[
    {
        "id": 1,
        "title": "Tuesdays with Morrie",
        "author": "Mitch Albom",
        "description": "A memoir about life lessons shared between a man and his dying professor every Tuesday."
    }
]
```

---

### 7. Retrieve Book Details
- **Method:** GET
- **URL:** `http://127.0.0.1:8000/api/books/1/`
- **Expected:** `200 OK`
```json
{
    "id": 1,
    "title": "Tuesdays with Morrie",
    "author": "Mitch Albom",
    "description": "A memoir about life lessons shared between a man and his dying professor every Tuesday."
}
```

---

### 8. Update a Book (Admin only)
- **Method:** PUT
- **URL:** `http://127.0.0.1:8000/api/books/1/`
- **Headers:** `Authorization: Bearer your_admin_token`
- **Body (raw JSON):**
```json
{
    "title": "Tuesdays with Morrie",
    "author": "Mitch Albom",
    "description": "An updated description of this beautiful memoir."
}
```
- **Expected:** `200 OK`

---

### 9. Delete a Book (Admin only)
- **Method:** DELETE
- **URL:** `http://127.0.0.1:8000/api/books/1/`
- **Headers:** `Authorization: Bearer your_admin_token`
- **Expected:** `204 No Content`

---

### 10. Add a Review to a Book
- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/books/2/reviews/`
- **Headers:** `Authorization: Bearer your_user_token`
- **Body (raw JSON):**
```json
{
    "rating": 5,
    "comment": "One of the most emotional books I have ever read!"
}
```
- **Expected:** `201 Created`
```json
{
    "id": 1,
    "book": 2,
    "user": "john",
    "rating": 5,
    "comment": "One of the most emotional books I have ever read!",
    "created_at": "2024-01-01T00:00:00Z"
}
```

---

### 11. Get All Reviews for a Book
- **Method:** GET
- **URL:** `http://127.0.0.1:8000/api/books/2/reviews/`
- **Expected:** `200 OK`
```json
[
    {
        "id": 1,
        "book": 2,
        "user": "john",
        "rating": 5,
        "comment": "One of the most emotional books I have ever read!",
        "created_at": "2024-01-01T00:00:00Z"
    }
]
```

---

### 12. Edit a Review (Owner only)
- **Method:** PUT
- **URL:** `http://127.0.0.1:8000/api/reviews/1/`
- **Headers:** `Authorization: Bearer your_user_token`
- **Body (raw JSON):**
```json
{
    "rating": 4,
    "comment": "Amazing book, but the ending made me cry for days!"
}
```
- **Expected:** `200 OK`

---

### 13. Delete a Review (Owner only)
- **Method:** DELETE
- **URL:** `http://127.0.0.1:8000/api/reviews/1/`
- **Headers:** `Authorization: Bearer your_user_token`
- **Expected:** `204 No Content`

---

##  Project Structure

```
BookWebsite/
├── BookWebsite/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── books/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
└── manage.py
```

---

## User Roles

| Role | Permissions |
|------|-------------|
| Guest | View books and reviews |
| Authenticated User | Add reviews, edit/delete own reviews, change password |
| Admin (is_staff) | All of the above + create, update, delete books |