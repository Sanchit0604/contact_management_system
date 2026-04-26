# ============================================================
# Project Title : Contact Management System (CRUD with Flask)
# Name          : [Your Name]
# Date          : April 2026
# Description   : A Flask-based contact manager that supports
#                 Create, Read, Update, Delete, and Search
#                 operations on contacts stored in memory.
# ============================================================

from flask import Flask, render_template, request, redirect, url_for

# Initialize the Flask application
app = Flask(__name__)

# -------------------------------------------------------
# In-memory contact storage (no database required)
# Each contact: id, name, phone, email
# -------------------------------------------------------
contacts = [
    {"id": 1, "name": "Aarav Sharma",   "phone": "9876543210", "email": "aarav@example.com"},
    {"id": 2, "name": "Priya Mehta",    "phone": "9123456780", "email": "priya@example.com"},
    {"id": 3, "name": "Rohan Gupta",    "phone": "9988776655", "email": "rohan@example.com"},
]

# Auto-incrementing ID counter
next_id = 4


# -------------------------------------------------------
# Route: Home — list all contacts (with optional search)
# -------------------------------------------------------
@app.route("/")
def index():
    """Display all contacts. Filter by search query if provided."""
    query = request.args.get("q", "").strip().lower()

    if query:
        # Search by name or phone number (case-insensitive)
        filtered = [
            c for c in contacts
            if query in c["name"].lower() or query in c["phone"]
        ]
    else:
        filtered = contacts  # Show all contacts if no search

    return render_template("index.html", contacts=filtered, query=query)


# -------------------------------------------------------
# Route: Add a new contact (GET = form, POST = save)
# -------------------------------------------------------
@app.route("/add", methods=["GET", "POST"])
def add_contact():
    """Handle creation of a new contact."""
    global next_id
    error = None  # Validation error message

    if request.method == "POST":
        name  = request.form.get("name",  "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()

        # Input validation: all fields must be non-empty
        if not name or not phone or not email:
            error = "All fields are required. Please fill in every field."
        else:
            # Append new contact to the list
            contacts.append({
                "id":    next_id,
                "name":  name,
                "phone": phone,
                "email": email
            })
            next_id += 1
            return redirect(url_for("index"))

    # GET or failed validation: render the form
    return render_template("add_contact.html", error=error)


# -------------------------------------------------------
# Route: Edit an existing contact (GET = pre-fill, POST = save)
# -------------------------------------------------------
@app.route("/edit/<int:contact_id>", methods=["GET", "POST"])
def edit_contact(contact_id):
    """Pre-fill and update an existing contact."""
    # Find the contact by ID
    contact = next((c for c in contacts if c["id"] == contact_id), None)

    if contact is None:
        return redirect(url_for("index"))  # Safety: contact not found

    error = None

    if request.method == "POST":
        name  = request.form.get("name",  "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not phone or not email:
            error = "All fields are required."
        else:
            # Update contact fields in-place
            contact["name"]  = name
            contact["phone"] = phone
            contact["email"] = email
            return redirect(url_for("index"))

    return render_template("edit_contact.html", contact=contact, error=error)


# -------------------------------------------------------
# Route: Delete a contact by ID
# -------------------------------------------------------
@app.route("/delete/<int:contact_id>")
def delete_contact(contact_id):
    """Remove a contact from the list by ID."""
    global contacts
    contacts = [c for c in contacts if c["id"] != contact_id]
    return redirect(url_for("index"))


# -------------------------------------------------------
# Run the development server
# -------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
