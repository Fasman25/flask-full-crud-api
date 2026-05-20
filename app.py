from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}


# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# GET / - Welcome route
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to the Event Management API"}), 200


# GET /events - Get all events
@app.route("/events", methods=["GET"])
def get_events():
    return jsonify([event.to_dict() for event in events]), 200

# POST /events - Create event
@app.route("/events", methods=["POST"])
def create_event():
    # Task 2 - Get JSON data
    data = request.get_json()

    # INPUT VALIDATION
    if not data or "title" not in data or not data["title"].strip():
        return jsonify({"error": "Title is required"}), 400

    # Task 3 - Process data (generate new ID)
    new_id = max([event.id for event in events], default=0) + 1

    new_event = Event(new_id, data["title"])
    events.append(new_event)

    # Task 4 - Return result
    return jsonify(new_event.to_dict()), 201

# PATCH /events/<id> - Update event title
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    # Task 2 - Find event
    event = None
    for e in events:
        if e.id == event_id:
            event = e
            break

    # Handle not found
    if not event:
        return jsonify({"error": "Event not found"}), 404

    data = request.get_json()

    # INPUT VALIDATION
    if not data or "title" not in data or not data["title"].strip():
        return jsonify({"error": "Title is required"}), 400

    # Task 3 - Update value
    event.title = data["title"]

    # Task 4 - Return result
    return jsonify(event.to_dict()), 200

# DELETE /events/<id> - Remove event
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    global events

    # Task 2 + 3 - Find and remove event
    event_exists = False

    for event in events:
        if event.id == event_id:
            event_exists = True
            break

    if not event_exists:
        return jsonify({"error": "Event not found"}), 404

    # Remove event
    events = [event for event in events if event.id != event_id]

    # Task 4 - Return result
    return jsonify({"message": "Event deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True)