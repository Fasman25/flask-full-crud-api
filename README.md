# Introduction

This project is a Full CRUD RESTful API built with Flask and Python for managing events.

The API allows users to:

- Create events using `POST`
- View events using `GET`
- Update events using `PATCH`
- Delete events using `DELETE`

The project uses an in-memory list of Python objects to simulate database behavior while following RESTful API conventions.

---

# Setup Instructions

## Fork and Clone the Repository

```bash
git clone <https://github.com/learn-co-curriculum/course-8-module-5-flask-full-crud-api-lab>
cd course-8-module-5-flask-full-crud-api-lab
```

---

# Install Dependencies

Using pipenv:

```bash
pipenv install
pipenv shell
```

Or using pip:

```bash
pip install flask
```

---

# Run the Application

```bash
python app.py
```

The server will run at:

```plaintext
http://127.0.0.1:5000
```

---

# API Routes

## GET /events

Returns all events.

### Example Response

```json
[
  {
    "id": 1,
    "title": "Tech Meetup"
  },
  {
    "id": 2,
    "title": "Python Workshop"
  }
]
```

Status Code:

```plaintext
200 OK
```

---

## POST /events

Creates a new event.

### Request Body

```json
{
  "title": "Hackathon"
}
```

### Example Response

```json
{
  "id": 3,
  "title": "Hackathon"
}
```

Status Code:

```plaintext
201 Created
```

---

## PATCH /events/<id>

Updates an existing event title.

### Request Body

```json
{
  "title": "Hackathon 2025"
}
```

### Example Response

```json
{
  "id": 1,
  "title": "Hackathon 2025"
}
```

Status Code:

```plaintext
200 OK
```

---

## DELETE /events/<id>

Deletes an event from the list.

### Example Response

```json
{
  "message": "Event deleted"
}
```

Status Code:

```plaintext
200 OK
```

---

# Error Handling

## Missing Title

If the request body is missing the `title` field:

```json
{
  "error": "Title is required"
}
```

Status Code:

```plaintext
400 Bad Request
```

---

## Event Not Found

If an event ID does not exist:

```json
{
  "error": "Event not found"
}
```

Status Code:

```plaintext
404 Not Found
```

---

# Best Practices Used

- RESTful route naming (`/events`)
- JSON request and response formatting
- Input validation using `request.get_json()`
- Proper HTTP status codes
- Reusable and readable code structure
- Inline comments for clarity

---

# Testing the API

You can test the API using:

- Postman
- curl
- Browser

Example:

```bash
curl -X POST http://127.0.0.1:5000/events \
-H "Content-Type: application/json" \
-d '{"title":"Hackathon"}'
```

---

# Future Improvements

Possible future enhancements include:

- Database integration with SQLAlchemy
- Persistent storage
- Authentication
- Flask Blueprints
- Better project structure for scalability

---

# Conclusion

This project demonstrates how to build a RESTful Flask API that supports full CRUD operations while handling JSON data and HTTP status codes correctly.

The project reinforces backend development concepts such as:

- Route handling
- Data mutation
- Error handling
- API design
- RESTful conventions

































